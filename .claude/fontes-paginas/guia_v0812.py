# Guia v0.8.12 (2026-11-30, saída B escolhida pelo usuário): o título do hero da Home passa a usar o token hero-wide
# (59px em 1440), o mesmo do hero de Softwares e Aplicativos, no lugar do display (80px). Versão local, sem publicar.
import io, os
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

def editar(rel, pares):
    p = os.path.join(raiz, rel); s = io.open(p, encoding='utf-8', newline='').read()
    crlf = '\r\n' in s
    for a, b in pares:
        if crlf: a, b = a.replace('\n', '\r\n'), b.replace('\n', '\r\n')
        assert s.count(a) == 1, (rel, a[:80], s.count(a))
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)

editar('index.html', [
 ('.display{font-size:var(--text-display);letter-spacing:var(--text-display--letter-spacing);line-height:1.04}',
  '.display{font-size:var(--text-hero-wide);letter-spacing:var(--text-hero-wide--letter-spacing);line-height:var(--text-hero-wide--line-height)}'),
])

G = 'design-system/design-system-site.md'
editar(G, [
 ('| 500 [v0.8.11] | Título do hero. Uma vez por página |',
  '| 500 [v0.8.11] | Título do hero. Uma vez por página. Desde a v0.8.12, a Home e Softwares e Aplicativos usam `hero-wide` no hero (E47) |'),
 ('| Título de hero em duas linhas largas, a primeira terminando no fim do bloco de texto ao lado, como no Sluice (Softwares e Aplicativos, E44) |',
  '| Título de hero em duas linhas largas, a primeira terminando no fim do bloco de texto ao lado, como no Sluice (Softwares e Aplicativos, E44). Desde a v0.8.12, também o título do hero da Home (E47) |'),
 ('> **Status:** v0.8.11 de 2026-11-30:',
  '> **Status:** v0.8.12 de 2026-11-30: o título do hero da Home passa ao token `hero-wide`, o mesmo do hero de Softwares e Aplicativos (3.3), evolução E47. v0.8.11 de 2026-11-30:'),
])
p = os.path.join(raiz, G); s = io.open(p, encoding='utf-8', newline='').read()
i = s.index('| E46 |'); j = s.index('\n', i)
s = s[:j] + ('\n| E47 | Hero da Home no tamanho de Softwares [v0.8.12] | Título do hero da Home no token `display` (80px em 1440) | '
             'Título do hero da Home no token `hero-wide` (59px em 1440), com o mesmo espaçamento e entrelinha do hero de Softwares e Aplicativos | Pedido do usuário em 2026-11-30 (saída B): padronizar o site pela página de Softwares |') + s[j:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)

for rel in ['index.html', 'servicos/inteligencia-artificial/index.html', 'servicos/terceirizacao/index.html', 'servicos/softwares-e-aplicativos/index.html',
            '.claude/fontes-paginas/ia/montar.py', '.claude/fontes-paginas/terceirizacao/modelo.html', '.claude/fontes-paginas/software/montar.py']:
    editar(rel, [('design system v0.8.11', 'design system v0.8.12')])
editar('README.md', [('design system do site (v0.8.11)', 'design system do site (v0.8.12)')])
print('ok')
