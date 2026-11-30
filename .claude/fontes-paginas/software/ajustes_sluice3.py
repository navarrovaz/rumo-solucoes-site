# Softwares e Aplicativos, ajuste 3 sobre o Sluice (2026-11-29, pedido do usuário), com medidas tiradas da referência em 1440:
# - faixa de logos: rótulo em mono 13px, sem ícone ("moving data for"); logos maiores;
# - botões do hero no tamanho da referência (52px de altura, 26px de margem lateral = .btn.lg);
# - top title mais perto do título;
# - ícone do top title igual ao da referência: grade 3 × 3 de quadradinhos, 5 acesos em X; gira 90° ao aparecer e mais 90° no hover;
# - títulos de seção em duas linhas (a parte em azul desce) e o texto ao lado alinhado pela última linha do título.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'ml-i' not in s, 'já aplicado'

def troca(a, b):
    global s
    assert s.count(a) == 1, (a[:90], s.count(a))
    s = s.replace(a, b)

ICONE = ('<svg class="ml-i" viewBox="0 0 13 13" aria-hidden="true"><path class="a" d="M0 0h3v3H0zM10 0h3v3h-3zM5 5h3v3H5zM0 10h3v3H0zM10 10h3v3h-3z"/>'
         '<path class="b" d="M5 0h3v3H5zM0 5h3v3H0zM10 5h3v3h-3zM5 10h3v3H5z"/></svg>')
troca("ml = lambda t: '<span class=\"ml\">%s</span>' % t",
      "ICONE = '" + ICONE + "'\nml = lambda t: '<span class=\"ml\">' + ICONE + t + '</span>'")
troca('<span class="ml rv">Desde 1997, do mainframe à nuvem</span>', '<span class="ml rv">""" + ICONE + r"""Desde 1997, do mainframe à nuvem</span>')
troca('<span class="ml" id="clT">Empresas que confiam na Rumo</span>', '<span class="cli-lb" id="clT">Empresas que confiam na Rumo</span>')
troca('<div class="hx-acts rv"><a class="btn btn-primary btn-luz sm" href="#contato">', '<div class="hx-acts rv"><a class="btn btn-primary btn-luz lg" href="#contato">')
troca('<a class="btn btn-secondary sm" href="mailto:comercial@rumosolucoes.com?subject=Softwares%20e%20aplicativos">Fale com um especialista</a></div>',
      '<a class="btn btn-secondary lg" href="mailto:comercial@rumosolucoes.com?subject=Softwares%20e%20aplicativos">Fale com um especialista</a></div>')

troca('.ml::before{content:"";width:8px;height:8px;flex:none;background:var(--brand);box-shadow:inset 0 0 0 2px var(--bg);outline:1px solid var(--brand)}',
      '.ml-i{width:13px;height:13px;flex:none;transition:transform var(--dur-slow) var(--ease-out)}\n'
      '.ml-i .a{fill:var(--brand)}.ml-i .b{fill:var(--brand);opacity:.3}\n'
      '.ml.in .ml-i,.in > .ml .ml-i,.in .ml .ml-i{transform:rotate(90deg)}\n'
      '.ml:hover .ml-i{transform:rotate(180deg)}')
troca('.hx-h{margin:20px 0 0;', '.hx-h{margin:10px 0 0;')
troca('.hx-cli .ml{flex:none;white-space:nowrap}', '.cli-lb{flex:none;white-space:nowrap;font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg-muted)}')
troca('.mq-t li{display:grid;place-items:center;width:190px;height:88px;flex:none}', '.mq-t li{display:grid;place-items:center;width:240px;height:104px;flex:none}')
troca('.mq-t img{width:auto;height:26px;', '.mq-t img{width:auto;height:36px;')
troca('.sh{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:end;margin-bottom:64px}',
      '.sh{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:last baseline;margin-bottom:64px}')
troca('.sh-t .h2{margin:0;text-wrap:balance}', '.sh-t .h2{margin:0}\n.sh-t .h2 .ac{display:block}')
troca('  .lm-svg path.vai{transition:none}\n}', '  .lm-svg path.vai{transition:none}\n  .ml-i{transition:none}\n}')
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
