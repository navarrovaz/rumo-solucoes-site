
/* ---------- manifesto (E69): as palavras acendem com a rolagem, como a S03 da Home; começa com a seção a 85% da tela e termina
   quando ela chega a 30%. Com movimento reduzido, a frase aparece inteira ---------- */
(function manifestoInfra(){
  const sec = $('.mf'), ws = $$('.mf-w'); if (!sec || !ws.length) return;
  if (reduce) { ws.forEach(w => w.classList.add('on')); return; }
  let raf = 0;
  const atualizar = () => {
    raf = 0; const r = sec.getBoundingClientRect(), vh = innerHeight;
    const p = Math.max(0, Math.min(1, (vh * .85 - r.top) / (vh * .55)));
    const n = Math.round(p * ws.length);
    ws.forEach((w, i) => w.classList.toggle('on', i < n));
  };
  addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(atualizar); }, { passive: true });
  addEventListener('resize', atualizar); atualizar();
})();
