# Softwares e Aplicativos: a seção "Stack que sustentamos" da Home (S10b), copiada da Home a cada montagem, logo abaixo do hero.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'stack_home' not in s, 'já aplicado'

bloco = r'''
# ------------------------------------------------------------------ 1b · stack que sustentamos (S10b): a mesma faixa da Home, copiada dela (stack_home)
_a = HOME.index('<section class="stack"'); _b = HOME.index('</section>', _a) + len('</section>')
stack = '<!-- S10b · Faixa de tecnologias: a mesma da Home -->\n' + HOME[_a:_b] + '\n\n'
assert 'Stack que sustentamos' in stack
'''
a = "\ni = T.index('<main id=\"top\">') + len('<main id=\"top\">'); j = T.index('</main>')\nT = T[:i] + '\\n\\n' + hero + tela"
assert s.count(a) == 1, 'ponto de montagem'
s = s.replace(a, bloco + a.replace('hero + tela', 'hero + stack + tela'))

css = r'''
/* 1b · stack que sustentamos: igual à Home (S10b) */
.stack{position:relative;padding-block:var(--section-y-tight)}
.stack .cap{text-align:center;color:var(--fg-subtle);margin:0}
.stack .marquee{margin-top:28px;border-radius:var(--radius-lg);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08),0 24px 48px -24px rgba(5,5,5,.9);-webkit-mask-image:none;mask-image:none}
.stack .marquee::before,.stack .marquee::after{content:"";position:absolute;top:0;bottom:0;width:120px;z-index:1;pointer-events:none}
.stack .marquee::before{left:0;background:linear-gradient(90deg,var(--color-ink-950),rgba(5,5,5,0));border-radius:var(--radius-lg) 0 0 var(--radius-lg)}
.stack .marquee::after{right:0;background:linear-gradient(270deg,var(--color-ink-950),rgba(5,5,5,0));border-radius:0 var(--radius-lg) var(--radius-lg) 0}
.stack .track .set{gap:0;padding-right:0}
.stack .tech{height:88px;padding:0 44px;box-shadow:inset -1px 0 0 rgba(255,255,255,.1)}
.stack .tech .gl{fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.stack .tech.t-java svg{color:var(--logo-java)}.stack .tech.t-dotnet svg{color:var(--logo-dotnet)}.stack .tech.t-python svg{color:var(--logo-python)}.stack .tech.t-javascript svg{color:var(--logo-javascript)}
.stack .tech.t-php svg{color:var(--logo-php)}.stack .tech.t-angular svg{color:var(--logo-angular)}.stack .tech.t-react svg{color:var(--logo-react)}.stack .tech.t-oracle svg{color:var(--logo-oracle)}
.stack .tech.t-mysql svg{color:var(--logo-mysql)}.stack .tech.t-mongodb svg{color:var(--logo-mongodb)}.stack .tech.t-postgresql svg{color:var(--logo-postgresql)}.stack .tech.t-aws svg{color:var(--logo-aws)}
.stack .tech.t-googlecloud svg{color:var(--logo-googlecloud)}.stack .tech.t-docker svg{color:var(--logo-docker)}.stack .tech.t-kubernetes svg{color:var(--logo-kubernetes)}.stack .tech.t-n8n svg{color:var(--logo-n8n)}
.stack .tech.t-claude svg{color:var(--logo-claude)}.stack .tech.t-gemini svg{color:var(--logo-gemini)}.stack .tech.t-redis svg{color:var(--logo-redis)}
'''
a = '\n/* 1 · hero (referência wild-hours, espelhada)'
assert s.count(a) == 1
s = s.replace(a, css + a)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
