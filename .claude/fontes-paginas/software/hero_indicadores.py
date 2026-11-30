# Hero de Softwares e Aplicativos (2026-11-29): 4 indicadores numa linha sob os botões, nas colunas 1 a 6 (lado escuro,
# sem tocar na foto); os cards de plataforma descem. Os mesmos números saem da seção "Números" para não se repetirem.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'rh-ind' not in s, 'já aplicado'

def troca(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)

IND = [('+70.000', 'Demandas entregues'), ('&lt; 2%', 'Taxa de erro'), ('70+', 'Especialistas'), ('5.0', 'Nota no Google')]
ind = '<div class="rh-ind rv">' + ''.join('<div><b>%s</b><span>%s</span></div>' % i for i in IND) + '</div>'
troca('Fale com um especialista</a></div>\n    </div>\n  </div>\n</section>',
      'Fale com um especialista</a></div>\n      ' + ind + '\n    </div>\n  </div>\n</section>')
# a seção de números sai da página (os dados agora estão no hero)
troca("T = T[:i] + '\\n\\n' + hero + sd_num + ", "T = T[:i] + '\\n\\n' + hero + ")

css = r'''
/* hero_indicadores (2026-11-29): linha de indicadores sob os botões, colunas 1 a 6 */
.rh-ind{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));width:100%;margin-top:20px;padding-top:20px;border-top:1px solid var(--border)}
.rh-ind div{display:flex;flex-direction:column;gap:4px;padding-right:16px}
.rh-ind div + div{padding-left:16px;box-shadow:inset 1px 0 0 var(--border)}
.rh-ind b{font-size:var(--text-h3);line-height:1.1;letter-spacing:var(--text-h3--letter-spacing);font-weight:600;color:var(--fg)}
.rh-ind span{font-size:var(--text-caption);color:var(--fg-muted)}
.rh .rh-tp{margin-top:72px}
@media (max-width:640px){.rh-ind{grid-template-columns:1fr 1fr;row-gap:16px}.rh-ind div:nth-child(3){padding-left:0;box-shadow:none}}
'''
b = "T = troca(T, '</style></head>', css + '</style></head>')"
assert s.count(b) == 1
s = s.replace(b, "css += r'''" + css + "'''\n" + b)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
