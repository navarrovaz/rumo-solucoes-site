# Hero de Softwares e Aplicativos: logos de clientes numa faixa na base do hero (de ponta a ponta do grid)
# e título um degrau menor (h2) com as 3 frentes em lista com fios. Escolhas do usuário em 2026-11-27.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'rh-faixa' not in s, 'já aplicado'

def troca(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)

# lista das 3 frentes entre o subtítulo e os botões; tira os logos do bloco de texto
troca('      <div class="rh-cli rv"><span>Empresas que confiam na Rumo</span><div class="rh-logos">""" + CLIENTES + r"""</div></div>\n', '')
troca('      <div class="rh-acts rv">',
      '      <ol class="rh-fr rv"><li><a href="#construir"><span>01</span>Aplicativos</a></li><li><a href="#construir"><span>02</span>Softwares sob medida</a></li><li><a href="#construir"><span>03</span>Remodelagem de sistemas legados</a></li></ol>\n      <div class="rh-acts rv">')
# faixa de clientes na base do hero, no grid de 12 colunas
troca('Fale com um especialista</a></div>\n    </div>\n  </div>\n</section>',
      'Fale com um especialista</a></div>\n    </div>\n  </div>\n  <div class="rh-faixa"><div class="wrap"><span>Empresas que confiam na Rumo</span><div class="rh-fl">""" + CLIENTES + r"""</div></div></div>\n</section>')

css = r'''
/* hero: título um degrau menor, 3 frentes com fios e faixa de clientes na base (2026-11-27) */
.rh{padding-bottom:160px}
.rh-tx{min-width:597px;gap:22px}
.rh-h1{font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing)}
.rh-fr{list-style:none;margin:4px 0 0;padding:0;width:100%;counter-reset:none}
.rh-fr li{border-top:1px solid var(--border-strong)}
.rh-fr li:last-child{border-bottom:1px solid var(--border-strong)}
.rh-fr a{display:flex;align-items:center;gap:16px;padding:13px 0;font-size:var(--text-body);color:var(--fg);transition:color var(--dur-fast),padding-left var(--dur-base) var(--ease-out)}
.rh-fr a span{font-family:var(--font-mono);font-size:var(--text-label);color:var(--brand-text)}
.rh-fr a:hover{padding-left:6px;color:var(--brand-text)}
.rh-acts{margin-top:6px}
.rh-faixa{position:absolute;left:0;right:0;bottom:0;z-index:2}
.rh-faixa .wrap{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:center;min-height:96px;border-top:1px solid rgba(255,255,255,.1)}
.rh-faixa span{grid-column:1/3;font-family:var(--font-mono);font-size:var(--text-mono-micro);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--fg-subtle)}
.rh-fl{grid-column:3/13;display:flex;justify-content:space-between;align-items:center;gap:24px}
.rh-fl img{width:auto;height:26px;filter:brightness(0) invert(1);opacity:.45;transition:opacity var(--dur-fast)}
.rh-fl img:hover{opacity:.9}
@media (min-width:961px){.rh .rh-dica{bottom:120px}}
@media (max-width:1100px){.rh-tx{min-width:0}}
@media (max-width:960px){
  .rh{padding-bottom:0}
  .rh-faixa{position:static;margin-top:48px}
  .rh-faixa .wrap{row-gap:16px;padding-block:24px}.rh-faixa span,.rh-fl{grid-column:1/-1}
  .rh-fl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}.rh-fl img{width:100%;max-width:120px;height:auto}
}
'''
a = '\n/* 1b · stack que sustentamos'
assert s.count(a) == 1
# o CSS novo precisa vir depois das regras do hero: entra no fim do bloco de CSS da página
b = "T = troca(T, '</style></head>', css + '</style></head>')"
assert s.count(b) == 1
s = s.replace(b, "css += r'''" + css + "'''\n" + b)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
