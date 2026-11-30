# Hero de Softwares e Aplicativos, ajuste 2 sobre o Sluice (2026-11-29, pedido do usuário):
# - pixels todos no azul da marca, com mais volume nos extremos, como na referência;
# - título em duas linhas, a primeira terminando no fim do bloco de texto paralelo, com a última palavra em azul;
# - botões alinhados ao bloco paralelo (base com base, como no Sluice).
# Saída B escolhida pelo usuário: novo token de tipografia --text-hero-wide (guia v0.8.9, E44).
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
raiz = os.path.abspath(os.path.join(aqui, '..', '..', '..'))

def editar(rel, pares):
    p = os.path.join(raiz, rel); s = io.open(p, encoding='utf-8').read()
    for a, b in pares:
        assert s.count(a) == 1, (rel, a[:80], s.count(a))
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8').write(s)

M = '.claude/fontes-paginas/software/montar.py'
assert 'hx-bl' not in io.open(os.path.join(raiz, M), encoding='utf-8').read(), 'já aplicado'

# ---------------------------------------------------------------- token e guia (saída B)
editar('design-system/tokens.css', [
 ('  --text-h1--font-weight: 600;\n',
  '  --text-h1--font-weight: 600;\n\n'
  '  /* Título de hero em linha larga (v0.8.9, E44): duas linhas, a primeira de ponta a ponta do grid de 1440px */\n'
  '  --text-hero-wide: clamp(2.25rem, 4.1vw, 3.75rem);\n'
  '  --text-hero-wide--line-height: 1.04;\n'
  '  --text-hero-wide--letter-spacing: -0.035em;\n'
  '  --text-hero-wide--font-weight: 600;\n'),
])
G = 'design-system/design-system-site.md'
editar(G, [
 ('| `h1` | `clamp(2.5rem, 4.4vw, 4rem)` | 64 / 40 | 1.04 | -0.035em | 600 | Título de página interna, CTA final |',
  '| `h1` | `clamp(2.5rem, 4.4vw, 4rem)` | 64 / 40 | 1.04 | -0.035em | 600 | Título de página interna, CTA final |\n'
  '| `hero-wide` [v0.8.9] | `clamp(2.25rem, 4.1vw, 3.75rem)` | 60 / 36 | 1.04 | -0.035em | 600 | Título de hero em duas linhas largas, a primeira terminando no fim do bloco de texto ao lado, como no Sluice (Softwares e Aplicativos, E44) |'),
 ('> **Status:** v0.8.8 de 2026-11-26:',
  '> **Status:** v0.8.9 de 2026-11-29: hero de Softwares e Aplicativos na blocagem do Sluice, com o título no novo token `hero-wide` (3.3), evolução E44. v0.8.8 de 2026-11-26:'),
])
p = os.path.join(raiz, G); s = io.open(p, encoding='utf-8').read()
i = s.index('| E43 |'); j = s.index('\n', i)
s = s[:j] + ('\n| E44 | Título de hero em linha larga [v0.8.9] | Título de página interna em `h1` (64px), que não cabe em duas linhas quando a primeira tem 43 caracteres | '
             'Token `hero-wide` (60px em 1440) para o título do hero de Softwares e Aplicativos fechar em duas linhas, a primeira terminando no fim do texto paralelo, com a última palavra em azul, como no getsluice.framer.website | Pedido do usuário em 2026-11-29 (saída B) |') + s[j:]
io.open(p, 'w', encoding='utf-8').write(s)

editar('README.md', [('design system do site (v0.8.8)', 'design system do site (v0.8.9)')])
editar('index.html', [('design system v0.8.8. */', 'design system v0.8.9. */')])
for rel in ['.claude/fontes-paginas/ia/montar.py', '.claude/fontes-paginas/terceirizacao/modelo.html', M]:
    q = os.path.join(raiz, rel); t = io.open(q, encoding='utf-8').read()
    assert 'design system v0.8.8' in t, rel
    io.open(q, 'w', encoding='utf-8').write(t.replace('design system v0.8.8', 'design system v0.8.9'))

# ---------------------------------------------------------------- hero: título em duas linhas, botões alinhados ao bloco paralelo
editar(M, [
 ("""    <h1 class="hx-h rv" id="hT"><span>Projetos sob medida,</span> <span>remodelagem de legados</span> <span class="ac">e integração de serviços.</span></h1>
    <div class="hx-pe">
      <div class="hx-acts rv">""",
  """    <div class="hx-bl">
    <h1 class="hx-h rv" id="hT"><span>Projetos sob medida, remodelagem de legados</span> <span>e integração de <em class="ac">serviços.</em></span></h1>
    <div class="hx-pe">
      <div class="hx-acts rv">"""),
 ("""integramos plataformas para impulsionar a eficiência e a evolução do seu negócio.</p>
    </div>
  </div>""",
  """integramos plataformas para impulsionar a eficiência e a evolução do seu negócio.</p>
    </div>
    </div>
  </div>"""),
 ('.hx-h{margin:20px 0 0;font-size:var(--text-h1);line-height:var(--text-h1--line-height);letter-spacing:var(--text-h1--letter-spacing);font-weight:600;color:var(--fg)}\n.hx-h span{display:block}',
  '.hx-bl{width:fit-content;max-width:100%}\n'
  '.hx-h{margin:20px 0 0;font-size:var(--text-hero-wide);line-height:var(--text-hero-wide--line-height);letter-spacing:var(--text-hero-wide--letter-spacing);font-weight:var(--text-hero-wide--font-weight);color:var(--fg)}\n'
  '.hx-h span{display:block;white-space:nowrap}\n.hx-h em{font-style:normal}'),
 ('.hx-pe{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:start;margin-top:40px}',
  '.hx-pe{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:end;margin-top:56px}'),
 ('  .hx-acts,.hx-p{grid-column:1/-1}.hx-p{margin-top:24px}',
  '  .hx-bl{width:auto}.hx-h span{white-space:normal}\n  .hx-acts,.hx-p{grid-column:1/-1}.hx-p{margin-top:24px}'),
])

# ---------------------------------------------------------------- pixels: todos azuis e mais volume nos extremos
editar(M, [
 ("""  const c = cv.getContext('2d'), C = [swRgb(swCor('--brand')), swRgb(swCor('--color-light-near')), swRgb(swCor('--color-light-core'))];
  const cel = 5; let W = 0, H = 0, S = [], F = [], raf = 0, on = false;
  const meia = x => { const k = Math.abs(x - W / 2) / (W / 2); return H * .03 + H * .46 * Math.pow(k, 1.4); };
  const novo = x0 => { const r = Math.random(); return { u: (Math.random() < .5 ? -1 : 1) * Math.pow(Math.random(), .75), x: x0 === undefined ? -Math.random() * W * .25 : x0, v: .5 + Math.random() * 1.7, L: 3 + Math.floor(Math.random() * 16), a: .2 + Math.random() * .8, cor: r < .72 ? C[0] : (r < .9 ? C[1] : C[2]) }; };
  const medir = () => { const r = cv.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0); S = Array.from({ length: Math.round(W / 2.4) }, () => novo(Math.random() * W)); F = Array.from({ length: Math.round(W * H / 700) }, () => [Math.floor(Math.random() * W / cel) * cel, Math.floor(Math.random() * H / cel) * cel]); };
  const quadro = () => {
    c.clearRect(0, 0, W, H); c.globalAlpha = .06; c.fillStyle = C[2]; F.forEach(p => c.fillRect(p[0], p[1], cel - 2, cel - 2));
    for (const s of S) {
      s.x += s.v; if (s.x - s.L * cel > W) Object.assign(s, novo());
      c.fillStyle = s.cor;
      for (let k = 0; k < s.L; k++) { const x = Math.floor((s.x - k * cel) / cel) * cel; if (x < 0 || x > W) continue; const y = Math.round((H / 2 + s.u * meia(x)) / cel) * cel; c.globalAlpha = s.a * (1 - k / s.L); c.fillRect(x, y, cel - 1, cel - 1); }
    }
    c.globalAlpha = 1;
  };""",
  """  const c = cv.getContext('2d'), AZ = swRgb(swCor('--brand'));
  const cel = 5; let W = 0, H = 0, S = [], F = [], raf = 0, on = false;
  const meia = x => { const k = Math.abs(x - W / 2) / (W / 2); return H * .03 + H * .47 * Math.pow(k, 1.3); };
  /* dois grupos: os que atravessam a gravata inteira e os de borda, que só aparecem longe do centro e dão volume aos extremos */
  const novo = (borda, x0) => ({ borda, u: (Math.random() < .5 ? -1 : 1) * (borda ? Math.random() : Math.pow(Math.random(), .8)), x: x0 === undefined ? -Math.random() * W * .25 : x0, v: .5 + Math.random() * 1.7, L: 3 + Math.floor(Math.random() * (borda ? 12 : 16)), a: .18 + Math.random() * .82 });
  const peso = (s, x) => { if (!s.borda) return 1; const k = Math.abs(x - W / 2) / (W / 2); return Math.max(0, Math.min(1, (k - .22) / .45)); };
  const medir = () => { const r = cv.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0);
    S = Array.from({ length: Math.round(W / 3) }, () => novo(false, Math.random() * W)).concat(Array.from({ length: Math.round(W / 1.25) }, () => novo(true, Math.random() * W)));
    F = Array.from({ length: Math.round(W * H / 700) }, () => [Math.floor(Math.random() * W / cel) * cel, Math.floor(Math.random() * H / cel) * cel]); };
  const quadro = () => {
    c.clearRect(0, 0, W, H); c.fillStyle = AZ; c.globalAlpha = .07; F.forEach(p => c.fillRect(p[0], p[1], cel - 2, cel - 2));
    for (const s of S) {
      s.x += s.v; if (s.x - s.L * cel > W) Object.assign(s, novo(s.borda));
      for (let k = 0; k < s.L; k++) { const x = Math.floor((s.x - k * cel) / cel) * cel; if (x < 0 || x > W) continue; const al = s.a * (1 - k / s.L) * peso(s, x); if (al < .02) continue; const y = Math.round((H / 2 + s.u * meia(x)) / cel) * cel; c.globalAlpha = al; c.fillRect(x, y, cel - 1, cel - 1); }
    }
    c.globalAlpha = 1;
  };"""),
])
print('ok')
