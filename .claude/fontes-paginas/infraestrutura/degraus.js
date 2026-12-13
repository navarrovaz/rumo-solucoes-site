
/* ---------- faixa de pixels em degraus (E66, aprovada pelo usuário e salva no Figma como BG/Pixel Steps). Desenha em todo canvas .px-deg:
   linhas de blocos de comprimentos variados, em degradê de ciano tirado dos tokens: claro à esquerda, profundo no centro (coberto pelo card)
   e vivo à direita; as duas linhas de cima ficam recortadas em degraus. Desenho parado, sem loop; a semente fixa (data-s, padrão 7) mantém
   o mesmo desenho ao redimensionar ---------- */
(function degrausInfra(){
  const telas = $$('.px-deg'); if (!telas.length) return;
  const P = [['--color-ice-300', 0], ['--color-rumo-400', .14], ['--color-rumo-600', .32], ['--color-rumo-800', .52], ['--color-rumo-700', .72], ['--color-rumo-500', .88], ['--color-rumo-400', 1]]
    .map(([v, t]) => [swCor(v), t]);
  const cor = t => {
    t = Math.max(0, Math.min(1, t)); let i = 1; while (i < P.length - 1 && P[i][1] < t) i++;
    const [a, ta] = P[i - 1], [b, tb] = P[i], k = (t - ta) / (tb - ta || 1);
    return swRgb(a.map((v, j) => Math.round(v + (b[j] - v) * k)));
  };
  const desenhar = cv => {
    const c = cv.getContext('2d'), r = cv.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1), W = r.width, H = r.height; if (!W || !H) return;
    cv.width = Math.round(W * d); cv.height = Math.round(H * d); c.setTransform(d, 0, 0, d, 0, 0); c.clearRect(0, 0, W, H);
    let s = +cv.dataset.s || 7; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
    const lin = W < 640 ? 16 : 28, nl = Math.ceil(H / lin);
    for (let l = 0; l < nl; l++) {
      const y = l * lin, h = Math.min(lin, H - y), desvio = (rnd() - .5) * .16;
      for (let x = 0, w = 0; x < W; x += w) {
        w = Math.min(W - x, lin * (1 + Math.floor(rnd() * 8)));
        if (l < 2 && rnd() < (l === 0 ? .55 : .25)) continue;
        const j = (rnd() - .5) * .34, g = c.createLinearGradient(x, 0, x + w, 0);
        g.addColorStop(0, cor(x / W + desvio + j)); g.addColorStop(1, cor((x + w) / W + desvio + j));
        c.fillStyle = g; c.fillRect(x, y, w + .5, h);
      }
    }
  };
  const tudo = () => telas.forEach(desenhar);
  tudo(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(tudo);
  let rz = 0; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(tudo, 150); });
})();
