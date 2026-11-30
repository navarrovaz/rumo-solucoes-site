# Hero de Softwares e Aplicativos na capa feita pelo usuário no Photoshop (2026-11-27, imagem 16):
# selo "• SOFTWARES E APLICATIVOS", título em 3 linhas todo em ciano, subtítulo maior e os dois botões.
# Saem a lista das 3 frentes, a faixa de clientes e a dica do cursor. O código sob o cursor continua.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'rh-capa' not in s, 'já aplicado'

def troca(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)

troca('<span class="rh-olho rv"><i>//</i> Desenvolvimento de softwares e aplicativos</span>',
      '<span class="rh-olho rh-capa rv">Softwares e aplicativos</span>')
troca('<h1 class="h1 rh-h1 rv" id="thT"><span class="ln">Seu negócio é único.</span><span class="ln ac">Sua solução também<br>deveria ser.</span></h1>',
      '<h1 class="h1 rh-h1 rv" id="thT"><span class="ln">Projetos sob medida,</span><span class="ln">remodelagem de legados</span><span class="ln">e integração de serviços.</span></h1>')
troca('      <ol class="rh-fr rv"><li><a href="#construir"><span>01</span>Aplicativos</a></li><li><a href="#construir"><span>02</span>Softwares sob medida</a></li><li><a href="#construir"><span>03</span>Remodelagem de sistemas legados</a></li></ol>\n', '')
i = s.index('  <div class="rh-faixa">'); j = s.index('</div></div></div>\n', i) + len('</div></div></div>\n')
s = s[:i] + s[j:]
troca('    <span class="rh-dica" aria-hidden="true">Passe o cursor sobre a foto para ver o código</span>\n', '')

css = r'''
/* hero na capa do usuário (2026-11-27): bloco nas colunas 6 a 12 alinhado à esquerda, título em ciano, subtítulo maior */
.rh{padding-bottom:72px}
.rh-tx{justify-self:start;width:auto;min-width:0;gap:26px}
.rh-olho.rh-capa{display:inline-flex;align-items:center;gap:12px;font-family:var(--font-sans);font-weight:600;color:var(--fg)}
.rh-olho.rh-capa::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--brand)}
.rh-h1{font-size:var(--text-h1);line-height:var(--text-h1--line-height);letter-spacing:var(--text-h1--letter-spacing);color:var(--brand-text)}
.rh-tx .lead{font-size:var(--text-h3);line-height:var(--text-lead--line-height);color:var(--fg-muted)}
.rh-acts{margin-top:8px}
@media (max-width:960px){.rh-h1 .ln{white-space:normal}.rh-tx .lead{font-size:var(--text-lead)}}
'''
b = "T = troca(T, '</style></head>', css + '</style></head>')"
assert s.count(b) == 1
s = s.replace(b, "css += r'''" + css + "'''\n" + b)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
