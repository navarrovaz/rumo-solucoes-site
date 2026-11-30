# Guia v0.8.8: retrato real olhando para a câmera no hero da página Softwares e Aplicativos (exceção à 7.2, E43).
import io, os
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
p = os.path.join(raiz, 'design-system', 'design-system-site.md')
s = io.open(p, encoding='utf-8').read()

def troca(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

troca('Evitar: aperto de mão, sorriso posado para a câmera, reunião encenada, foto clara e saturada sem tratamento (manual 10.5 e 15.4).',
      'Evitar: aperto de mão, sorriso posado para a câmera, reunião encenada, foto clara e saturada sem tratamento (manual 10.5 e 15.4).\n\n'
      '**Exceção [v0.8.8]:** no hero da página Softwares e Aplicativos, um colaborador real da Rumo, com autorização de uso da imagem, olha para a câmera diante de um monitor com código (`assets/softwares/hero.webp`), por decisão do usuário (E43). '
      'A foto ocupa a parte esquerda do hero e se dissolve no preto à direita e na base; o texto fica à direita, sobre no máximo 55% de véu `#050505`. Sob o cursor, a foto revela código (máscara radial); o botão "Ver código" mostra tudo. Vale só para retratos reais e autorizados; pessoas geradas por IA seguem proibidas como colaboradores (7.4).')

i = s.index('| E42 |'); j = s.index('\n', i)
s = s[:j] + ('\n| E43 | Retrato no hero de Softwares e Aplicativos [v0.8.8] | Fotos de desenvolvimento sem olhar para a câmera; sorriso posado na lista "Evitar" (7.2) | '
             'Retrato real de colaborador, autorizado, olhando para a câmera, à esquerda do hero (estrutura do wild-hours-611915.framer.app espelhada), com código revelado sob o cursor | Pedido do usuário em 2026-11-26; colaborador real confirmado por ele |') + s[j:]

troca('> **Status:** v0.8.7 de 2026-11-25:', '> **Status:** v0.8.8 de 2026-11-26: retrato real de colaborador no hero da página Softwares e Aplicativos, exceção à 7.2, evolução E43. v0.8.7 de 2026-11-25:')
io.open(p, 'w', encoding='utf-8').write(s)

for nome, a, b in [('README.md', 'design system do site (v0.8.7)', 'design system do site (v0.8.8)'), ('index.html', 'design system v0.8.7. */', 'design system v0.8.8. */')]:
    q = os.path.join(raiz, nome); t = io.open(q, encoding='utf-8').read()
    assert t.count(a) == 1, nome
    io.open(q, 'w', encoding='utf-8').write(t.replace(a, b))
for rel in ['.claude/fontes-paginas/ia/montar.py', '.claude/fontes-paginas/terceirizacao/modelo.html', '.claude/fontes-paginas/software/montar.py']:
    q = os.path.join(raiz, rel); t = io.open(q, encoding='utf-8').read()
    io.open(q, 'w', encoding='utf-8').write(t.replace('design system v0.8.7', 'design system v0.8.8'))
print('ok')
