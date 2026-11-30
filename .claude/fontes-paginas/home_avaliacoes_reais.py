# Home, S17 (2026-11-30, pedido do usuário, versão local): os depoimentos ilustrativos dão lugar às avaliações reais
# do perfil da Rumo no Google, só as de clientes (sem as de pessoas da Rumo nem as que falam da empresa como lugar para trabalhar).
# Texto como está no Google; nome no formato primeiro nome + inicial do sobrenome; avatar com as iniciais (sem foto).
# Perfil lido em 2026-11-30: 28 avaliações, média 5,0.
import io, os, re
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
H = os.path.join(raiz, 'index.html')
s = io.open(H, encoding='utf-8', newline='').read()
assert 'av-ini' not in s, 'já aplicado'

AV = [  # (nome exibido, iniciais, texto)
 ('Maria Eduarda Q.', 'MQ', 'Sou muito bem atendida em todas as minhas demandas, possuem profissionais atenciosos e muito bem qualificados, recomendo.'),
 ('Kenia N.', 'KN', 'Ótimo atendimento!'),
 ('Guilherme M.', 'GM', 'Empresa competente de total qualidade e confiabilidade... Funcionários educados e comprometidos.'),
 ('Antonio F.', 'AF', 'Muito bom! Empresa séria, altamente focada nos seus clientes e funcionários e com muita transparência nas suas atitudes e decisões.'),
 ('Douglas W.', 'DW', 'Ótima empresa.'),
 ('Verônica F.', 'VF', 'Excelente empresa.'),
]
def card(nome, ini, txt, esc):
    return ('<article class="av-card"%s><div class="av-top"><span class="av-ava av-ini" aria-hidden="true">%s</span><span class="av-who"><b>%s</b><span>Avaliação no Google</span></span>'
            '<span class="av-tag av-nota" aria-label="5 de 5 estrelas">★★★★★</span></div><p class="av-txt">%s</p></article>') % (' aria-hidden="true"' if esc else '', ini, nome, txt)
def linha(itens, inv, esc_todos):
    a = ''.join(card(*c, esc_todos) for c in itens); b = ''.join(card(*c, True) for c in itens)
    return '<div class="marquee av-row%s"><div class="track"><div class="set">%s</div><div class="set" aria-hidden="true">%s</div></div></div>' % (' av-inv' if inv else '', a, b)

ini = s.index('    <h2 class="vb-sr" id="av">Depoimentos ilustrativos</h2>')
fim = s.index('    </div>\n  </section>', ini) if '    </div>\n  </section>' in s[ini:ini+60000] else s.index('    </div>\r\n  </section>', ini)
novo = ('    <h2 class="vb-sr" id="av">Avaliações de clientes no Google</h2>\n'
        '    <!-- Avaliações reais do perfil da Rumo no Google, só de clientes (lidas em 2026-11-30): texto como está no Google, nome com a inicial do sobrenome -->\n'
        '    <p class="av-resumo rv"><b>5,0</b> <span class="av-est" aria-hidden="true">★★★★★</span> 28 avaliações no Google</p>\n'
        '    <div class="av-rows rv">\n'
        '        ' + linha(AV[:3], False, False) + '\n'
        '        ' + linha(AV[3:], True, False) + '\n')
s = s[:ini] + novo + s[fim:]

css = '''
/* ---------- S17: avaliações reais do Google (2026-11-30): iniciais no lugar da foto, estrelas no lugar do selo "Ilustrativo" ---------- */
.av-ini{display:grid;place-items:center;background:rgba(0,172,229,.14);color:var(--brand-text);font-size:var(--text-button);font-weight:600;letter-spacing:.02em}
.av-nota{color:var(--brand-text);letter-spacing:.12em}
.av-resumo{margin:0 0 32px;text-align:center;font-family:var(--font-mono);font-size:var(--text-small);color:var(--fg-muted)}
.av-resumo b{font-family:var(--font-sans);font-size:var(--text-h4);font-weight:500;color:var(--fg);margin-right:6px}
.av-est{color:var(--brand-text);letter-spacing:.12em;margin-right:8px}
'''
assert s.count('</style></head>') == 1
s = s.replace('</style></head>', css + '</style></head>')
io.open(H, 'w', encoding='utf-8', newline='').write(s)
print('ok')
