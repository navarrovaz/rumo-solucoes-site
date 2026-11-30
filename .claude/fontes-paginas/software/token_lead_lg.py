# v0.8.9: token de subtítulo maior (lead-lg, 24px) para o subtítulo do hero de Softwares e Aplicativos fechar em 3 linhas
# dentro do grid, como na capa do usuário (E44).
import io, os
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))

def editar(rel, pares):
    p = os.path.join(raiz, rel); s = io.open(p, encoding='utf-8').read()
    for a, b in pares:
        assert s.count(a) == 1, (rel, a[:70])
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8').write(s)

editar('design-system/tokens.css', [
 ('  --text-lead--letter-spacing: -0.005em;\n',
  '  --text-lead--letter-spacing: -0.005em;\n\n'
  '  /* Subtítulo de hero maior (v0.8.9, E44): ao lado de título h1, para fechar em 3 linhas na largura do título */\n'
  '  --text-lead-lg: clamp(1.25rem, 1.7vw, 1.5rem);\n'
  '  --text-lead-lg--line-height: 1.5;\n'),
])
G = 'design-system/design-system-site.md'
editar(G, [
 ('| `lead` | `clamp(1.125rem, 1.4vw, 1.25rem)` | 20 / 18 | 1.55 | -0.005em | 400 | Parágrafo abaixo do título |',
  '| `lead` | `clamp(1.125rem, 1.4vw, 1.25rem)` | 20 / 18 | 1.55 | -0.005em | 400 | Parágrafo abaixo do título |\n'
  '| `lead-lg` [v0.8.9] | `clamp(1.25rem, 1.7vw, 1.5rem)` | 24 / 20 | 1.5 | -0.005em | 400 | Subtítulo de hero ao lado de título `h1`, na largura do título (E44) |'),
 ('> **Status:** v0.8.8 de 2026-11-26:',
  '> **Status:** v0.8.9 de 2026-11-27: hero de Softwares e Aplicativos na capa do usuário, com o subtítulo no novo token `lead-lg` (3.3), evolução E44. v0.8.8 de 2026-11-26:'),
])
p = os.path.join(raiz, G); s = io.open(p, encoding='utf-8').read()
i = s.index('| E43 |'); j = s.index('\n', i)
s = s[:j] + ('\n| E44 | Subtítulo de hero maior [v0.8.9] | Lead de no máximo 20px (3.3) | '
             'Token `lead-lg` (24px no desktop) para o subtítulo do hero de Softwares e Aplicativos fechar em 3 linhas na largura do título, como na capa feita pelo usuário: selo, título de 3 linhas todo em ciano e dois botões | Pedido do usuário em 2026-11-27 |') + s[j:]
io.open(p, 'w', encoding='utf-8').write(s)

editar('README.md', [('design system do site (v0.8.8)', 'design system do site (v0.8.9)')])
editar('index.html', [('design system v0.8.8. */', 'design system v0.8.9. */')])
for rel in ['.claude/fontes-paginas/ia/montar.py', '.claude/fontes-paginas/terceirizacao/modelo.html', '.claude/fontes-paginas/software/montar.py']:
    q = os.path.join(raiz, rel); t = io.open(q, encoding='utf-8').read()
    io.open(q, 'w', encoding='utf-8').write(t.replace('design system v0.8.8', 'design system v0.8.9'))

editar('.claude/fontes-paginas/software/montar.py', [
 ('.rh-tx .lead{font-size:var(--text-h3);line-height:var(--text-lead--line-height);color:var(--fg-muted)}',
  '.rh-tx .lead{font-size:var(--text-lead-lg);line-height:var(--text-lead-lg--line-height);color:var(--fg-muted)}'),
])
print('ok')
