# Volta a página Softwares e Aplicativos ao backup de 2026-11-26 e desfaz a v0.8.9 do guia (hero centralizado, E44).
# A nota 5.0 do Google continua na base (fato confirmado pelo usuário).
import io, os, shutil
aqui = os.path.dirname(os.path.abspath(__file__))
raiz = os.path.abspath(os.path.join(aqui, '..', '..', '..'))
bk = os.path.join(aqui, 'backups', '2026-11-26-badaro')

# guarda a versão de hoje antes de sobrescrever
hoje = os.path.join(aqui, 'backups', '2026-11-27-hero-central')
os.makedirs(hoje, exist_ok=True)
for f in ['montar.py', 'modelo.html', 'gerar.mjs']:
    shutil.copy(os.path.join(aqui, f), hoje)
shutil.copy(os.path.join(raiz, 'assets', 'softwares', 'hero.webp'), os.path.join(hoje, 'hero.webp'))

for f in ['montar.py', 'modelo.html', 'gerar.mjs']:
    shutil.copy(os.path.join(bk, f), os.path.join(aqui, f))
shutil.copy(os.path.join(bk, 'hero.webp'), os.path.join(raiz, 'assets', 'softwares', 'hero.webp'))

def editar(rel, pares):
    p = os.path.join(raiz, rel); s = io.open(p, encoding='utf-8').read()
    for a, b in pares:
        assert s.count(a) == 1, (rel, a[:70])
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8').write(s)

G = 'design-system/design-system-site.md'
editar(G, [
 ('Desde a v0.8.9 (E44) a foto fica centralizada em tela cheia, com as laterais escurecidas por véu `#050505` de até 70% sob o texto; título, subtítulo e a nota do Google ficam nas colunas 1 a 4, e o card do diagnóstico gratuito, o botão e três itens separados por fios, nas colunas 9 a 12.',
  'A foto ocupa a parte esquerda do hero e se dissolve no preto à direita e na base; o texto fica à direita, sobre no máximo 55% de véu `#050505`.'),
 ('> **Status:** v0.8.9 de 2026-11-27: hero de Softwares e Aplicativos com a foto centralizada e a nota 5.0 do Google (7.2), evolução E44. v0.8.8 de 2026-11-26:',
  '> **Status:** v0.8.8 de 2026-11-26:'),
])
p = os.path.join(raiz, G); s = io.open(p, encoding='utf-8').read()
i = s.index('\n| E44 |'); j = s.index('\n', i + 1)
s = s[:i] + s[j:]
io.open(p, 'w', encoding='utf-8').write(s)

editar('README.md', [('design system do site (v0.8.9)', 'design system do site (v0.8.8)')])
editar('index.html', [('design system v0.8.9. */', 'design system v0.8.8. */')])
for rel in ['.claude/fontes-paginas/ia/montar.py', '.claude/fontes-paginas/terceirizacao/modelo.html', '.claude/fontes-paginas/software/montar.py']:
    q = os.path.join(raiz, rel); t = io.open(q, encoding='utf-8').read()
    io.open(q, 'w', encoding='utf-8').write(t.replace('design system v0.8.9', 'design system v0.8.8'))
print('ok')
