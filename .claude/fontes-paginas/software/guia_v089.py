# v0.8.9: hero de Softwares e Aplicativos com a foto centralizada (referência do usuário) e a nota 5.0 do Google.
# Atualiza a exceção da 7.2 (E43 → E44), a base (nota no Google) e as citações de versão.
import io, os
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))

def editar(rel, pares):
    p = os.path.join(raiz, rel); s = io.open(p, encoding='utf-8').read()
    for a, b in pares:
        assert s.count(a) == 1, (rel, a[:70])
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8').write(s)

G = 'design-system/design-system-site.md'
editar(G, [
 ('A foto ocupa a parte esquerda do hero e se dissolve no preto à direita e na base; o texto fica à direita, sobre no máximo 55% de véu `#050505`.',
  'Desde a v0.8.9 (E44) a foto fica centralizada em tela cheia, com as laterais escurecidas por véu `#050505` de até 70% sob o texto; título, subtítulo e a nota do Google ficam nas colunas 1 a 4, e o card do diagnóstico gratuito, o botão e três itens separados por fios, nas colunas 9 a 12.'),
 ('> **Status:** v0.8.8 de 2026-11-26:',
  '> **Status:** v0.8.9 de 2026-11-27: hero de Softwares e Aplicativos com a foto centralizada e a nota 5.0 do Google (7.2), evolução E44. v0.8.8 de 2026-11-26:'),
])
p = os.path.join(raiz, G); s = io.open(p, encoding='utf-8').read()
i = s.index('| E43 |'); j = s.index('\n', i)
s = s[:j] + ('\n| E44 | Hero de Softwares e Aplicativos centralizado [v0.8.9] | Retrato à esquerda e texto à direita (E43) | '
             'Foto do colaborador centralizada em tela cheia, texto à esquerda e diagnóstico à direita, na referência enviada pelo usuário; selo "Nota 5.0 no Google" com o "G" e as estrelas em branco, sem as cores do Google | Pedido do usuário em 2026-11-27; nota 5.0 confirmada por ele |') + s[j:]
io.open(p, 'w', encoding='utf-8').write(s)

editar('README.md', [('design system do site (v0.8.8)', 'design system do site (v0.8.9)')])
editar('index.html', [('design system v0.8.8. */', 'design system v0.8.9. */')])
for rel in ['.claude/fontes-paginas/ia/montar.py', '.claude/fontes-paginas/terceirizacao/modelo.html', '.claude/fontes-paginas/software/montar.py']:
    q = os.path.join(raiz, rel); t = io.open(q, encoding='utf-8').read()
    io.open(q, 'w', encoding='utf-8').write(t.replace('design system v0.8.8', 'design system v0.8.9'))

editar('rumo-cowork/knowledge/rumo.md', [
 ('**Outras parcerias históricas:** IBM e Avnet Technologies (desde 2004, ver seção 2).',
  '**Avaliação no Google (usuário, 2026-11-27):** a Rumo tem nota 5.0 no Google. Pode ser exibida no site como "Nota 5.0 no Google".\n\n'
  '**Outras parcerias históricas:** IBM e Avnet Technologies (desde 2004, ver seção 2).'),
])
print('ok')
