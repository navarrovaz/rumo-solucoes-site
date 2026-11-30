# Guia v0.8.5: perguntas frequentes no modelo da Terceirização em todas as páginas e faixa de tecnologias em bloco com divisórias.
import io, os
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
p = os.path.join(raiz, 'design-system', 'design-system-site.md')
s = io.open(p, encoding='utf-8').read()

def troca(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

troca('| **S10b** | Faixa de tecnologias [v0.5] | Logos da stack (`rumo-cowork/knowledge/rumo.md`, seção 5.1) em marquee | Escura | M09. Na Home, logo abaixo do hero |',
      '| **S10b** | Faixa de tecnologias [v0.5, v0.8.5] | Logos da stack (`rumo-cowork/knowledge/rumo.md`, seção 5.1) em marquee, dentro do grid, num bloco `ink-950` com contorno de 1px, cantos `radius-lg` e as pontas esmaecendo para o preto; cada tecnologia numa célula de 88px com divisória vertical, logo de 32px e nome de 20px (E40) | Escura | M09. Na Home, logo abaixo do hero; na página de IA, no pé do hero, sem legenda |')
troca('| **S13** | Perguntas frequentes [v0.5] | Acordeão à direita; título, lead e link para especialista fixos à esquerda | Escura | Nenhum. Respostas só com fatos de `rumo-cowork/knowledge/rumo.md` |',
      '| **S13** | Perguntas frequentes [v0.5, v0.8.5] | Padrão único em todas as páginas, no modelo da Terceirização (E40): título centralizado (rótulo, `h2` e lead opcional) e, abaixo, uma coluna de 820px com as perguntas em pílulas `radius-lg` (degradê `ink-925` → `ink-950`, contorno de 1px quase apagado); a aberta ganha contorno ciano e um fio claro na base, e o "+" gira para "×" em `brand`. A primeira começa aberta e só uma fica aberta por vez | Escura | Nenhum. Respostas só com fatos de `rumo-cowork/knowledge/rumo.md` |')

i = s.index('| E39 |'); j = s.index('\n', i)
s = s[:j] + ('\n| E40 | Perguntas frequentes e faixa de tecnologias padronizadas [v0.8.5] | Cada página com o seu acordeão (Home em duas colunas com fios, IA em lista com fios) e faixa da Home solta de ponta a ponta | '
             'S13 no modelo da Terceirização em todas as páginas e S10b em bloco escuro com células e divisórias, igual ao hero da página de IA | Pedido do usuário em 2026-11-24 |') + s[j:]

troca('> **Status:** v0.8.4 aprovada em 2026-11-23',
      '> **Status:** v0.8.5 de 2026-11-24: perguntas frequentes no modelo da Terceirização em todas as páginas (S13) e faixa de tecnologias da Home no bloco com divisórias da página de IA (S10b), evolução E40. v0.8.4 aprovada em 2026-11-23')
io.open(p, 'w', encoding='utf-8').write(s)

for nome, a, b in [('README.md', 'design system do site (v0.8.4)', 'design system do site (v0.8.5)'),
                   ('index.html', 'design system v0.8.4. */', 'design system v0.8.5. */')]:
    q = os.path.join(raiz, nome); t = io.open(q, encoding='utf-8').read()
    assert t.count(a) == 1, nome
    io.open(q, 'w', encoding='utf-8').write(t.replace(a, b))
for q in [os.path.join(raiz, '.claude', 'fontes-paginas', 'ia', 'montar.py'), os.path.join(raiz, '.claude', 'fontes-paginas', 'terceirizacao', 'modelo.html')]:
    t = io.open(q, encoding='utf-8').read()
    io.open(q, 'w', encoding='utf-8').write(t.replace('design system v0.8.4', 'design system v0.8.5'))
print('ok')
