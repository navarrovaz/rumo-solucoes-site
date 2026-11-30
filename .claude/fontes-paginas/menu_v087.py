# v0.8.7: o menu de Serviços perde "Aplicativos Mobile" e "Software" vira "Softwares e Aplicativos".
import io, os
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

def editar(rel, pares):
    p = os.path.join(raiz, rel); s = io.open(p, encoding='utf-8').read()
    for a, b in pares:
        assert s.count(a) == 1, (rel, a[:70])
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8').write(s)

editar('index.html', [
    ('          <li><a href="#software">Software</a></li>\n          <li><a href="#aplicativos">Aplicativos Mobile</a></li>\n',
     '          <li><a href="#software">Softwares e Aplicativos</a></li>\n'),
    ('<a class="sub" href="#software">Software</a><a class="sub" href="#aplicativos">Aplicativos Mobile</a>',
     '<a class="sub" href="#software">Softwares e Aplicativos</a>'),
    ('design system v0.8.6. */', 'design system v0.8.7. */'),
])
editar('README.md', [('design system do site (v0.8.6)', 'design system do site (v0.8.7)')])

G = 'design-system/design-system-site.md'
editar(G, [
    ('Lista simples, só com os nomes das subpáginas, nada de ícone, descrição ou card de destaque (o mega menu foi recusado, E36). Serviços: Terceirização, Software, Aplicativos Mobile, Inteligência Artificial, Infraestrutura.',
     'Lista simples, só com os nomes das subpáginas, nada de ícone, descrição ou card de destaque (o mega menu foi recusado, E36). Serviços: Terceirização, Softwares e Aplicativos, Inteligência Artificial, Infraestrutura [v0.8.7, E42].'),
    ('  /software                     Software (desenvolvimento sob medida)\n  /aplicativos-mobile           Aplicativos Mobile\n',
     '  /softwares-e-aplicativos      Softwares e Aplicativos (sistemas sob medida e aplicativos mobile, v0.8.7)\n'),
    ('> **Status:** v0.8.6 de 2026-11-24:',
     '> **Status:** v0.8.7 de 2026-11-25: no menu de Serviços, "Software" e "Aplicativos Mobile" viram um item só, "Softwares e Aplicativos" (10.5, 12.1), evolução E42. v0.8.6 de 2026-11-24:'),
])
p = os.path.join(raiz, G); s = io.open(p, encoding='utf-8').read()
i = s.index('| E41 |'); j = s.index('\n', i)
s = s[:j] + ('\n| E42 | Menu de Serviços com quatro itens [v0.8.7] | Cinco itens, com Software e Aplicativos Mobile separados (E37) | '
             '"Softwares e Aplicativos" num item só, apontando para o card de software da Home até a subpágina existir; "Aplicativos Mobile" sai do menu (desktop e celular) | Pedido do usuário em 2026-11-25 |') + s[j:]
io.open(p, 'w', encoding='utf-8').write(s)

for rel in ['.claude/fontes-paginas/ia/montar.py', '.claude/fontes-paginas/terceirizacao/modelo.html']:
    q = os.path.join(raiz, rel); t = io.open(q, encoding='utf-8').read()
    io.open(q, 'w', encoding='utf-8').write(t.replace('design system v0.8.6', 'design system v0.8.7'))
print('ok')
