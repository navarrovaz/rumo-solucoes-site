
/* ---------- monitoramento: o painel ilustrativo de status desenha a linha de atividade, que corre devagar enquanto o painel está na tela.
   Pausa fora da tela; com movimento reduzido, a linha fica parada ---------- */
(function monitorInfra(){
  const ln = $('#mnLinha'); if (!ln) return;
  const N = 48, W = 320, H = 56; let s = 11, pts = [];
  const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const novo = () => { const base = H * .55 + Math.sin(pts.length * .5) * 6; return Math.max(6, Math.min(H - 6, base + (rnd() - .5) * 22)); };
  for (let i = 0; i < N; i++) pts.push(novo());
  const pintar = () => { const p = pts.map((y, i) => `${(i * W / (N - 1)).toFixed(1)},${y.toFixed(1)}`).join(' '); ln.setAttribute('points', p); };
  pintar(); if (reduce) return;
  let t = 0;
  const passo = () => { pts.shift(); pts.push(novo()); pintar(); };
  swVisivel(ln.closest('.mn-pn'), () => { clearInterval(t); t = setInterval(passo, 900); }, () => clearInterval(t));
})();
