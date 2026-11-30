# Hero de Softwares e Aplicativos espelhado (2026-11-29): foto nova com a pessoa à direita, ocupando o hero inteiro,
# ancorada embaixo e à direita; bloco de texto nas colunas 1 a 6, alinhado à margem esquerda do grid.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'rh-espelho' not in s, 'já aplicado'

def troca(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)

troca('hero.webp" width="1440" height="900"', 'hero.webp" width="1920" height="1080"')
troca('.rh-tx{justify-self:stretch;grid-column:6/12;gap:20px}', '.rh-tx{justify-self:stretch;grid-column:1/7;gap:20px}')

css = r'''
/* rh-espelho · hero espelhado: foto à direita no hero inteiro, texto nas colunas 1 a 6 (2026-11-29) */
.rh-foto{left:0;right:0;width:auto}
.rh-foto img{left:auto;top:auto;right:0;bottom:0;width:auto;height:84%;max-width:none;object-fit:initial;object-position:initial}
.rh-foto::after{background:linear-gradient(90deg,var(--bg) 0%,rgba(5,5,5,.7) 32%,rgba(5,5,5,.3) 46%,rgba(5,5,5,0) 58%),linear-gradient(180deg,var(--bg) 0%,rgba(5,5,5,0) 30%,rgba(5,5,5,0) 72%,var(--bg) 100%)}
.rh-cod{padding-left:48%}
@media (max-width:960px){
  .rh-foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:72% 40%}
  .rh-foto::after{background:linear-gradient(180deg,rgba(5,5,5,.4) 0%,rgba(5,5,5,0) 25%,rgba(5,5,5,0) 55%,var(--bg) 100%)}
}
'''
b = "T = troca(T, '</style></head>', css + '</style></head>')"
assert s.count(b) == 1
s = s.replace(b, "css += r'''" + css + "'''\n" + b)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
