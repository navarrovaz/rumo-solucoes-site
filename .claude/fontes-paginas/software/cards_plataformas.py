# Softwares e Aplicativos: logo abaixo do hero, 4 cards de plataforma (iOS, Android, Web, Híbrido) diagramados como os
# cards de número da SoftDesign (referência do usuário, imagem 22): ícone, nome grande, subtítulo de 3 linhas e texto curto.
# Borda animada girando no hover, como nas outras páginas. Substitui a declaração (escolha do usuário em 2026-11-29).
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'sd_tp' not in s, 'já aplicado'

bloco = r'''
# ------------------------------------------------------------------ cards_plataformas · iOS, Android, Web e Híbrido
ICO_TP = {
 'ios': '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M10 5h4"/><path d="M11 19h2"/>',
 'android': '<rect x="5" y="9" width="14" height="10" rx="2"/><path d="M8 9a4 4 0 0 1 8 0"/><path d="m8 4 1.5 2.5"/><path d="m16 4-1.5 2.5"/><path d="M10 13h.01"/><path d="M14 13h.01"/>',
 'web': '<circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
 'hib': '<rect x="3" y="4" width="8" height="14" rx="2"/><rect x="13" y="6" width="8" height="14" rx="2"/><path d="M7 15h.01"/><path d="M17 17h.01"/>',
}
TP = [('ios', 'iOS', 'Aplicativos nativos para iPhone', 'Projetados para performance, segurança e experiência do usuário.'),
      ('android', 'Android', 'Aplicativos nativos para Android', 'Integrados aos sistemas que a sua empresa já usa.'),
      ('web', 'Web', 'Sistemas e aplicações responsivas', 'Portais e sistemas que funcionam em qualquer navegador.'),
      ('hib', 'Híbrido', 'Um código para iOS e Android', 'Aplicativos multiplataforma, com React Native.')]
sd_tp = (r"""<!-- S04 · Plataformas (referência do usuário: cards de número da SoftDesign): ícone, nome grande, subtítulo e texto; borda animada no hover -->
<section class="sec sd-tp" id="plataformas" aria-labelledby="tpT">
  <div class="wrap">
    <h2 class="sr-only" id="tpT">Plataformas para as quais desenvolvemos</h2>
    <div class="tp-g">""" + ''.join('<article class="tp rv" tabindex="0"><span class="giro" aria-hidden="true"></span><span class="ict">%s</span><b class="tp-n">%s</b><h3 class="tp-t">%s</h3><p>%s</p></article>'
                                  % (svg(ICO_TP[k]), n, t, d) for k, n, t, d in TP) + r"""</div>
  </div>
</section>

""")
'''
a = "T = T[:i] + '\\n\\n' + hero + sd_dec + sd_num"
assert s.count(a) == 1, 'composição'
s = s.replace(a, a.replace('hero + sd_dec + sd_num', 'hero + sd_tp + sd_num'))
h = "\ni = T.index('<main id=\"top\">') + len('<main id=\"top\">'); j = T.index('</main>')\nT = T[:i] + '\\n\\n' + hero + sd_tp"
assert s.count(h) == 1, 'ponto do bloco'
s = s.replace(h, bloco + h)

css = r'''
/* cards_plataformas (2026-11-29): diagramação dos cards de número da SoftDesign, no preto da Rumo */
.tp-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.tp{position:relative;isolation:isolate;overflow:hidden;display:flex;flex-direction:column;align-items:flex-start;padding:32px;border-radius:var(--radius-panel);background:linear-gradient(160deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgba(255,255,255,.08);transition:transform var(--dur-base) var(--ease-out),box-shadow var(--dur-base) var(--ease-out);outline:0}
.tp > *:not(.giro){position:relative;z-index:1}
.tp .giro::after{background:linear-gradient(160deg,var(--color-ink-925),var(--color-ink-950))}
.tp:hover,.tp:focus-visible{transform:translateY(-4px);box-shadow:0 30px 60px -30px rgba(0,172,229,.5)}
.tp:hover .giro,.tp:focus-visible .giro{opacity:1}
.tp:hover .ict,.tp:focus-visible .ict{background:var(--brand);color:var(--on-brand);box-shadow:0 0 0 6px rgba(0,172,229,.12),0 0 28px -6px rgba(0,172,229,.7)}
.tp .ict{margin-bottom:28px}
.tp-n{font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing);font-weight:600;color:var(--fg)}
.tp-t{margin:14px 0 0;font-size:var(--text-h3);line-height:var(--text-h3--line-height);letter-spacing:var(--text-h3--letter-spacing);font-weight:500;color:var(--fg)}
.tp p{margin-top:28px;color:var(--fg-muted);font-size:var(--text-small)}
@media (max-width:1100px){.tp-g{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){.tp-g{grid-template-columns:1fr}.tp{padding:28px}}
'''
b = "T = troca(T, '</style></head>', css + '</style></head>')"
assert s.count(b) == 1
s = s.replace(b, "css += r'''" + css + "'''\n" + b)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
