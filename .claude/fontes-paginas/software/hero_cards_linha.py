# Hero de Softwares e Aplicativos: sai o código dos vazios; os 3 cards de UI saem de cima da foto e viram uma linha
# sob os botões, com a mesma largura e altura, ocupando as colunas 6 a 12 (escolha do usuário em 2026-11-27).
import io, os, re
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'rh-ucs' not in s, 'já aplicado'

def corta(ini, fim, novo=''):
    global s
    i = s.index(ini); j = s.index(fim, i) + len(fim)
    s = s[:i] + novo + s[j:]

# HTML: tira o código e os cards flutuantes; os cards entram depois dos botões
L = s.split('\n')
n0 = len(L)
L = [l for l in L if not (l.startswith('  <div class="rh-viva"') or l.startswith('  <div class="rh-cards"'))]
assert n0 - len(L) == 2, 'linhas do código e dos cards'
s = '\n'.join(L)
CHKV = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
cards = ('<div class="rh-ucs rv" aria-hidden="true">'
         '<div class="uc2"><span class="uc2-l">Integração</span><b>ERP ⇄ CRM</b><span class="uc2-v ok">' + CHKV + 'Sincronizado agora</span></div>'
         '<div class="uc2"><span class="uc2-l">Deploy</span><b>api-pedidos v2.4.0</b><span class="uc2-v"><span class="uc2-br"><i></i></span>Concluído</span></div>'
         '<div class="uc2"><span class="uc2-l">Painel</span><b>1.284 pedidos hoje</b><span class="uc2-v"><span class="uc2-bars"><i style="height:40%"></i><i style="height:58%"></i><i style="height:46%"></i><i style="height:72%"></i><i style="height:64%"></i><i style="height:90%"></i></span><em>+12%</em></span></div>'
         '</div>')
a = 'Fale com um especialista</a></div>\n    </div>\n  </div>\n</section>'
assert s.count(a) == 1, 'fim do hero'
s = s.replace(a, 'Fale com um especialista</a></div>\n      ' + cards + '\n    </div>\n  </div>\n</section>')

# JS: tira a digitação e o parallax dos cards antigos
corta('/* ---------- hero: código digitado sozinho nos vazios', '})();\n\n')

css = r'''
/* hero: cards de UI em linha sob os botões, nas colunas 6 a 12 (2026-11-27) */
.rh-tx{justify-self:stretch}
.rh-ucs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;width:100%;margin-top:14px}
.uc2{display:flex;flex-direction:column;gap:8px;padding:18px 20px;border-radius:var(--radius-lg);background:rgba(5,5,5,.72);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
.uc2-l{font-family:var(--font-mono);font-size:var(--text-mono-micro);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--fg-subtle)}
.uc2 b{font-weight:600;font-size:var(--text-body);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.uc2-v{display:flex;align-items:center;gap:10px;height:28px;font-size:var(--text-caption);color:var(--fg-muted)}
.uc2-v.ok{color:var(--color-neon-green)}
.uc2-v .ico{width:16px;height:16px}
.uc2-br{flex:1;height:4px;border-radius:var(--radius-pill);background:var(--color-neon-green)}
.uc2-bars{flex:1;display:flex;align-items:flex-end;gap:4px;height:28px}
.uc2-bars i{flex:1;border-radius:var(--radius-xs) var(--radius-xs) 0 0;background:linear-gradient(180deg,var(--color-light-near),var(--brand))}
.uc2-v em{font-style:normal;color:var(--color-neon-green)}
@media (max-width:640px){.rh-ucs{grid-template-columns:1fr}}
'''
b = "T = troca(T, '</style></head>', css + '</style></head>')"
assert s.count(b) == 1
s = s.replace(b, "css += r'''" + css + "'''\n" + b)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
