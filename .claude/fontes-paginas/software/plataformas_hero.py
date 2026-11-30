# Softwares e Aplicativos (2026-11-29): tira os cards de UI do hero; os 4 cards de plataforma sobem para dentro do hero,
# abaixo do texto; a borda de cada card tem uma cor e gira o tempo todo, em revezamento do iOS ao Híbrido;
# o subtítulo do card Web fica em duas linhas ("Aplicações responsivas").
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
raiz = os.path.abspath(os.path.join(aqui, '..', '..', '..'))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'rh-tp' not in s, 'já aplicado'

def troca(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)

# 1) sem os cards de UI no hero
L = s.split('\n'); n0 = len(L)
L = [l for l in L if not l.startswith('      <div class="rh-ucs rv"')]
assert n0 - len(L) == 1
s = '\n'.join(L)
# 2) subtítulo do Web
troca("('web', 'Web', 'Sistemas e aplicações responsivas',", "('web', 'Web', 'Aplicações responsivas',")
# 3) cards de plataforma dentro do hero, depois do bloco de texto
troca("T = T[:i] + '\\n\\n' + hero + sd_tp + sd_num",
      "_a = sd_tp.index('<div class=\"tp-g\">'); _b = sd_tp.index('</article></div>') + len('</article></div>')\n"
      "tp_html = '<div class=\"wrap rh-tp\" role=\"region\" aria-label=\"Plataformas para as quais desenvolvemos\">' + sd_tp[_a:_b] + '</div>'\n"
      "hero = hero.replace('\\n</section>', '\\n  ' + tp_html + '\\n</section>', 1)\n"
      "T = T[:i] + '\\n\\n' + hero + sd_num")

css = r'''
/* plataformas no hero (2026-11-29): texto no alto e os 4 cards logo abaixo; borda com cor por card, girando em revezamento */
.rh{flex-direction:column;align-items:stretch;justify-content:flex-start;padding:150px 0 72px}
.rh-tp{position:relative;z-index:2;margin-top:64px;width:100%}
@media (min-width:961px){.rh-foto img{top:80px;bottom:auto;height:min(80vh,720px)}}
.tp .giro{opacity:0;animation:revez calc(var(--dur-cinematic) * 12) linear infinite}
.tp:nth-child(2) .giro,.tp:nth-child(2) .giro::before{animation-delay:calc(var(--dur-cinematic) * 3)}
.tp:nth-child(3) .giro,.tp:nth-child(3) .giro::before{animation-delay:calc(var(--dur-cinematic) * 6)}
.tp:nth-child(4) .giro,.tp:nth-child(4) .giro::before{animation-delay:calc(var(--dur-cinematic) * 9)}
.tp:hover .giro,.tp:focus-visible .giro{opacity:0}
.tp:nth-child(2) .giro::before{background:conic-gradient(from 0deg,rgba(61,220,151,0) 0deg,rgba(61,220,151,0) 200deg,rgba(61,220,151,.45) 260deg,var(--color-neon-green) 320deg,var(--color-light-core) 345deg,rgba(61,220,151,0) 360deg)}
.tp:nth-child(3) .giro::before{background:conic-gradient(from 0deg,rgba(155,140,255,0) 0deg,rgba(155,140,255,0) 200deg,rgba(155,140,255,.45) 260deg,var(--color-neon-violet) 320deg,var(--color-light-core) 345deg,rgba(155,140,255,0) 360deg)}
.tp:nth-child(4) .giro::before{background:conic-gradient(from 0deg,rgba(155,140,255,0) 0deg,rgba(155,140,255,0) 200deg,var(--color-neon-violet) 270deg,var(--brand) 320deg,var(--color-light-core) 345deg,rgba(0,172,229,0) 360deg)}
@keyframes revez{0%{opacity:0}3%{opacity:1}22%{opacity:1}27%{opacity:0}100%{opacity:0}}
@media (prefers-reduced-motion:reduce){.tp .giro{animation:none;opacity:1}.tp .giro::before{animation:none}}
@media (max-width:960px){.rh{padding:72px 0 48px}.rh-tp{margin-top:40px}}
'''
b = "T = troca(T, '</style></head>', css + '</style></head>')"
assert s.count(b) == 1
s = s.replace(b, "css += r'''" + css + "'''\n" + b)
io.open(p, 'w', encoding='utf-8').write(s)

# guia: o revezamento contínuo da borda entra como exceção à 9.5 (v0.8.8 ainda não publicada)
g = os.path.join(raiz, 'design-system', 'design-system-site.md'); t = io.open(g, encoding='utf-8').read()
a = '- loops chamativos perto de texto de leitura. **Exceção [v0.8.4]:**'
assert t.count(a) == 1
t = t.replace(a, '- loops chamativos perto de texto de leitura. **Exceção [v0.8.8]:** no hero da página Softwares e Aplicativos, os 4 cards de plataforma têm a borda animada girando o tempo todo, em revezamento do iOS ao Híbrido, cada um com uma cor (ciano, verde, violeta e violeta com ciano), por pedido do usuário; com movimento reduzido, as bordas ficam acesas e paradas. **Exceção [v0.8.4]:**')
io.open(g, 'w', encoding='utf-8').write(t)
print('ok')
