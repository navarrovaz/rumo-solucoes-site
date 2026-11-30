# Guia v0.8.11 (2026-11-30, saída B escolhida pelo usuário): títulos do site em peso 500 e espaçamento -0,04em,
# como na página Softwares e Aplicativos. Os títulos de todas as páginas leem os tokens de h1 (regra base h1,h2,h3,h4),
# então a troca nos tokens vale para o site inteiro. Versão local, sem publicar.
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

editar('design-system/tokens.css', [
 ('  --text-display--font-weight: 600;', '  --text-display--font-weight: 500;'),
 ('  --text-h1--letter-spacing: -0.035em;\n  --text-h1--font-weight: 600;', '  --text-h1--letter-spacing: -0.04em;\n  --text-h1--font-weight: 500;'),
 ('  --text-hero-wide--letter-spacing: -0.035em;\n  --text-hero-wide--font-weight: 600;', '  --text-hero-wide--letter-spacing: -0.04em;\n  --text-hero-wide--font-weight: 500;'),
 ('  --text-h2--letter-spacing: -0.03em;\n  --text-h2--font-weight: 600;', '  --text-h2--letter-spacing: -0.04em;\n  --text-h2--font-weight: 500;'),
 ('  --text-h3--font-weight: 600;', '  --text-h3--font-weight: 500;'),
])

G = 'design-system/design-system-site.md'
editar(G, [
 ('| `display` | `clamp(2.75rem, 5.6vw, 5rem)` | 80 / 44 | 1.02 | -0.04em | 600 |', '| `display` | `clamp(2.75rem, 5.6vw, 5rem)` | 80 / 44 | 1.02 | -0.04em | 500 [v0.8.11] |'),
 ('| `h1` | `clamp(2.5rem, 4.4vw, 4rem)` | 64 / 40 | 1.04 | -0.035em | 600 |', '| `h1` | `clamp(2.5rem, 4.4vw, 4rem)` | 64 / 40 | 1.04 | -0.04em [v0.8.11] | 500 [v0.8.11] |'),
 ('| `hero-wide` [v0.8.9] | `clamp(2.25rem, 4.1vw, 3.75rem)` | 60 / 36 | 1.04 | -0.035em | 600 |', '| `hero-wide` [v0.8.9] | `clamp(2.25rem, 4.1vw, 3.75rem)` | 60 / 36 | 1.04 | -0.04em [v0.8.11] | 500 [v0.8.11] |'),
 ('| `h2` | `clamp(2rem, 3.4vw, 3rem)` | 48 / 32 | 1.08 | -0.03em | 600 |', '| `h2` | `clamp(2rem, 3.4vw, 3rem)` | 48 / 32 | 1.08 | -0.04em [v0.8.11] | 500 [v0.8.11] |'),
 ('| `h3` | `clamp(1.375rem, 2vw, 1.75rem)` | 28 / 22 | 1.2 | -0.02em | 600 |', '| `h3` | `clamp(1.375rem, 2vw, 1.75rem)` | 28 / 22 | 1.2 | -0.02em | 500 [v0.8.11] |'),
 ('| Display, H1, H2, H3 | **600 (SemiBold)**, como na Lumora |',
  '| Display, H1, H2, H3 | **500 (Medium)** [v0.8.11], como nos títulos da página Softwares e Aplicativos (E46). Até a v0.8.10 era 600 (SemiBold), como na Lumora |'),
])
p = os.path.join(raiz, G); s = io.open(p, encoding='utf-8', newline='').read()
a = '> **Status:** v0.8.10 de 2026-11-29:'
assert s.count(a) == 1
s = s.replace(a, '> **Status:** v0.8.11 de 2026-11-30: títulos do site (display, h1, hero-wide, h2 e h3) em peso 500 e espaçamento -0,04em, como na página Softwares e Aplicativos (3.2, 3.3), evolução E46. v0.8.10 de 2026-11-29:')
i = s.index('| E45 |'); j = s.index('\n', i)
s = s[:j] + ('\n| E46 | Títulos em peso 500 [v0.8.11] | Display, H1, H2 e H3 em 600 (SemiBold), com espaçamento de -0,035em a -0,03em | '
             'Títulos em 500 (Medium) e espaçamento de -0,04em no display, h1, hero-wide e h2, iguais aos títulos da página Softwares e Aplicativos. A regra base dos títulos lê os tokens de h1, então vale para todas as páginas | Pedido do usuário em 2026-11-30 (saída B): padronizar o site pela tipografia da página de Softwares |') + s[j:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)

# versão citada
for rel in ['index.html', 'servicos/inteligencia-artificial/index.html', 'servicos/terceirizacao/index.html', 'servicos/softwares-e-aplicativos/index.html']:
    editar(rel, [('design system v0.8.10', 'design system v0.8.11')])
p = os.path.join(raiz, 'README.md'); t = io.open(p, encoding='utf-8', newline='').read()
assert 'design system do site (v0.8.10)' in t
io.open(p, 'w', encoding='utf-8', newline='').write(t.replace('design system do site (v0.8.10)', 'design system do site (v0.8.11)'))
for rel in ['.claude/fontes-paginas/ia/montar.py', '.claude/fontes-paginas/terceirizacao/modelo.html', '.claude/fontes-paginas/software/montar.py']:
    q = os.path.join(raiz, rel); t = io.open(q, encoding='utf-8', newline='').read()
    for v in ('v0.8.9', 'v0.8.10'):
        t = t.replace('design system ' + v, 'design system v0.8.11')
    io.open(q, 'w', encoding='utf-8', newline='').write(t)
print('ok')
