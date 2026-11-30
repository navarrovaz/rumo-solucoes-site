# Hero de Softwares e Aplicativos: mesma capa do usuário, com tamanhos menores, como nas referências dele (2026-11-27):
# título h2 (48px), subtítulo lead (20px), botões no tamanho padrão e bloco nas colunas 6 a 11.
# O token lead-lg (24px) deixa de ser usado: sai de tokens.css e o guia volta para a v0.8.8.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
raiz = os.path.abspath(os.path.join(aqui, '..', '..', '..'))

def editar(rel, pares):
    p = os.path.join(raiz, rel); s = io.open(p, encoding='utf-8').read()
    for a, b in pares:
        assert s.count(a) == 1, (rel, a[:70])
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8').write(s)

M = '.claude/fontes-paginas/software/montar.py'
editar(M, [
 ('.rh-h1{font-size:var(--text-h1);line-height:var(--text-h1--line-height);letter-spacing:var(--text-h1--letter-spacing);color:var(--fg)}',
  '.rh-h1{font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing);color:var(--fg)}'),
 ('.rh-tx .lead{font-size:var(--text-lead-lg);line-height:var(--text-lead-lg--line-height);color:var(--fg-muted)}',
  '.rh-tx .lead{font-size:var(--text-lead);line-height:var(--text-lead--line-height);color:var(--fg-muted)}'),
 ('.rh-tx{justify-self:stretch}',
  '.rh-tx{justify-self:stretch;grid-column:6/12;gap:20px}\n.rh-acts .btn.lg{height:auto;padding:12px 20px;font-size:var(--text-button)}'),
 ('<a class="btn btn-primary lg btn-luz" href="#contato">Solicitar proposta """ + SETA + r"""</a><a class="btn btn-secondary lg" href="mailto:comercial@rumosolucoes.com?subject=Softwares%20e%20aplicativos">Fale com um especialista</a>',
  '<a class="btn btn-primary btn-luz" href="#contato">Solicitar proposta """ + SETA + r"""</a><a class="btn btn-secondary" href="mailto:comercial@rumosolucoes.com?subject=Softwares%20e%20aplicativos">Fale com um especialista</a>'),
])
s = io.open(os.path.join(raiz, M), encoding='utf-8').read()
s = s.replace('.rh-acts .btn.lg{height:auto;padding:12px 20px;font-size:var(--text-button)}\n', '')
io.open(os.path.join(raiz, M), 'w', encoding='utf-8').write(s)

# token e guia: desfaz a v0.8.9
editar('design-system/tokens.css', [
 ('\n  /* Subtítulo de hero maior (v0.8.9, E44): ao lado de título h1, para fechar em 3 linhas na largura do título */\n'
  '  --text-lead-lg: clamp(1.25rem, 1.7vw, 1.5rem);\n'
  '  --text-lead-lg--line-height: 1.5;\n', ''),
])
G = 'design-system/design-system-site.md'
editar(G, [
 ('\n| `lead-lg` [v0.8.9] | `clamp(1.25rem, 1.7vw, 1.5rem)` | 24 / 20 | 1.5 | -0.005em | 400 | Subtítulo de hero ao lado de título `h1`, na largura do título (E44) |', ''),
 ('> **Status:** v0.8.9 de 2026-11-27: hero de Softwares e Aplicativos na capa do usuário, com o subtítulo no novo token `lead-lg` (3.3), evolução E44. v0.8.8 de 2026-11-26:',
  '> **Status:** v0.8.8 de 2026-11-26:'),
])
p = os.path.join(raiz, G); s = io.open(p, encoding='utf-8').read()
i = s.index('\n| E44 |'); j = s.index('\n', i + 1)
s = s[:i] + s[j:]
io.open(p, 'w', encoding='utf-8').write(s)
editar('README.md', [('design system do site (v0.8.9)', 'design system do site (v0.8.8)')])
editar('index.html', [('design system v0.8.9. */', 'design system v0.8.8. */')])
for rel in ['.claude/fontes-paginas/ia/montar.py', '.claude/fontes-paginas/terceirizacao/modelo.html', M]:
    q = os.path.join(raiz, rel); t = io.open(q, encoding='utf-8').read()
    io.open(q, 'w', encoding='utf-8').write(t.replace('design system v0.8.9', 'design system v0.8.8'))
print('ok')
