
/* ---------- hero: painel dos serviços (E67). Ao trocar de aba, a frase do serviço é digitada, com a marcação e os termos entre colchetes
   em destaque. Sozinho, o painel passa pelos seis serviços (a próxima aba 3,5 s depois de a frase terminar); pausa com o cursor ou o foco
   no painel e fora da tela, e para de vez quando a pessoa escolhe uma aba. Com movimento reduzido, troca direto e não passa sozinho ---------- */
(function painelInfra(){
  const pn = $('#ihPn'), tx = $('#ihPnTx'); if (!pn || !tx) return;
  const abas = [...pn.querySelectorAll('.ih-tab')];
  const partes = t => t.split(/(<[^>]+>|\[[^\]]+\])/).filter(Boolean);
  const montar = (t, n, cursor) => {
    tx.textContent = ''; let falta = n === undefined ? Infinity : n;
    for (const p of partes(t)) {
      if (falta <= 0) break;
      const pedaco = p.slice(0, falta); falta -= pedaco.length;
      if (/^[<[]/.test(p)) { const sp = document.createElement('span'); sp.className = 'tg'; sp.textContent = pedaco; tx.appendChild(sp); }
      else tx.appendChild(document.createTextNode(pedaco));
    }
    if (cursor) { const c = document.createElement('span'); c.className = 'cur'; tx.appendChild(c); }
  };
  let atual = 0, tmr = 0, raf = 0, digitando = false, auto = !reduce, visivel = false, parado = false;
  // altura fixa pela frase mais longa, para o painel não pular ao trocar
  const fixar = () => {
    if (digitando) return;
    tx.style.minHeight = ''; let m = 0;
    for (const a of abas) { montar(a.dataset.t); m = Math.max(m, tx.offsetHeight); }
    tx.style.minHeight = m + 'px'; montar(abas[atual].dataset.t);
  };
  const agendar = () => { clearTimeout(tmr); if (auto && visivel && !parado && !digitando) tmr = setTimeout(() => ir((atual + 1) % abas.length), 3500); };
  const ir = i => {
    atual = i; cancelAnimationFrame(raf); clearTimeout(tmr);
    abas.forEach((a, k) => a.setAttribute('aria-selected', k === i));
    const t = abas[i].dataset.t;
    if (reduce) { montar(t); return; }
    const t0 = performance.now(), total = t.length; digitando = true;
    const passo = now => {
      const n = Math.min(total, Math.floor((now - t0) / 18));
      montar(t, n, n < total);
      if (n < total) raf = requestAnimationFrame(passo); else { digitando = false; agendar(); }
    };
    raf = requestAnimationFrame(passo);
  };
  abas.forEach((a, i) => a.addEventListener('click', () => { auto = false; ir(i); }));
  pn.addEventListener('keydown', e => {
    const k = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!k || !e.target.classList.contains('ih-tab')) return;
    e.preventDefault(); const i = (atual + k + abas.length) % abas.length; auto = false; ir(i); abas[i].focus();
  });
  const pausa = v => { parado = v; if (v) clearTimeout(tmr); else agendar(); };
  pn.addEventListener('mouseenter', () => pausa(true)); pn.addEventListener('mouseleave', () => pausa(false));
  pn.addEventListener('focusin', () => pausa(true)); pn.addEventListener('focusout', () => pausa(false));
  fixar();
  let rz = 0; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(fixar, 150); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fixar);
  swVisivel(pn, () => { visivel = true; agendar(); }, () => { visivel = false; clearTimeout(tmr); });
})();
