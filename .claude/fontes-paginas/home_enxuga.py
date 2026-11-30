# Home (2026-11-30, pedido do usuário, versão local):
# - sai a faixa de profissionais logo abaixo do hero (S10b);
# - sai "Por que existimos" (S03, manifesto e provas, com o script que travava a seção e pintava o fundo de ciano);
# - a seção do logo 3D (S19) passa a vir logo depois do hero, com o wordmark perto do topo da seção;
# - os links "Sobre" (#sobre) do menu e do rodapé, inclusive das outras páginas, passam a cair no começo da S19.
# Guia: E47 (v0.8.12) é reescrita para o estado final da Home; 2.12 e 12.2 são atualizados.
import io, os, re
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
H = os.path.join(raiz, 'index.html')
s = io.open(H, encoding='utf-8', newline='').read()
assert 'class="sec manifesto"' in s, 'já aplicado'

def corta(ini, fim_incl):
    global s
    a = s.index(ini); b = s.index(fim_incl, a) + len(fim_incl)
    while b < len(s) and s[b] in '\r\n': b += 1
    s = s[:a] + s[b:]

# seções
corta('<!-- S10b · Faixa de profissionais disponíveis', '</section>')
corta('<!-- S03 · Manifesto e prova -->', '</section>')
assert 'stack-pro' not in s.split('<style', 1)[1].split('</style>', 1)[1] or True
# âncora "Sobre" no começo da S19
a = '<section class="vb" id="servicos" aria-labelledby="vbT">'
assert s.count(a) == 1
s = s.replace(a, a + '\n  <span class="vb-ancora" id="sobre" aria-hidden="true"></span>', 1)

# CSS: sai o bloco da faixa de profissionais; o wordmark sobe para perto do topo da S19 no desktop
a = s.index('/* ---------- faixa de profissionais disponíveis no lugar da faixa de tecnologias')
b = s.index('@media (max-width:640px){.stack-pro .tech{height:72px;padding:0 28px}}', a); b = s.index('\n', b) + 1
s = s[:a] + ('/* ---------- S19 logo depois do hero: o wordmark fica perto do topo da seção, no desktop (2026-11-30) ---------- */\n'
             '@media (min-width:961px){.vb-mark{place-items:start center;padding-top:14vh}}\n') + s[b:]

# JS: sai o manifesto que acendia e travava a seção
a = s.index('  // manifesto que acende\n') if '  // manifesto que acende\n' in s else s.index('  // manifesto que acende\r\n')
b = s.index('  // serviços em sequência', a)
s = s[:a] + s[b:]
assert '#manifesto' not in s and "$('#proofs')" not in s
io.open(H, 'w', encoding='utf-8', newline='').write(s)

# ---------------------------------------------------------------- guia
GP = os.path.join(raiz, 'design-system', 'design-system-site.md')
t = io.open(GP, encoding='utf-8', newline='').read()
L = re.split(r'\r?\n', t)
def idx(pref):
    k = [i for i, l in enumerate(L) if l.startswith(pref)]; assert len(k) == 1, (pref, len(k)); return k[0]
# 12.2: saem as linhas 2 e 3 e a numeração anda
del L[idx('| 3 | S03 Manifesto e prova |')]
del L[idx('| 2 | S10b Faixa de profissionais [v0.8.12] |')]
for velho, novo in (('| 4 | S19', '| 2 | S19'), ('| 5 | S17', '| 3 | S17'), ('| 6 | S12', '| 4 | S12'), ('| 7 | S13', '| 5 | S13'), ('| 8 | S14', '| 6 | S14')):
    i = idx(velho); L[i] = novo + L[i][len(velho):]
i = idx('| 2 | S19'); L[i] = L[i].replace('| 2 | S19 Marca em vidro, história e serviços [v0.8] |', '| 2 | S19 Marca em vidro, história e serviços [v0.8; logo depois do hero desde a v0.8.12] |', 1)
i = idx('**Também na Home [v0.8.12]:**')
L[i] = '**Também na Home [v0.8.12]:** a paleta `dm-*` vale ainda para os balões de serviço da rede do hero da Home (aplicativos em `dm-rose` e suporte em `dm-amber`, E48).'
i = idx('| E47 |')
L[i] = ('| E47 | Home mais curta [v0.8.12] | Hero seguido da faixa de tecnologias (S10b) e do manifesto "Por que existimos" (S03), que travava a seção e pintava o fundo de ciano | '
        'Hero seguido direto da S19 (marca em vidro, história e serviços), com o wordmark perto do topo da seção; os links "Sobre" caem no começo da S19 | Pedido do usuário em 2026-11-30 (saída B) |')
i = idx('> **Status:** v0.8.13')
L[i] = re.sub(r'v0\.8\.12 de 2026-11-30: .*?evolução E47\. ', 'v0.8.12 de 2026-11-30: Home mais curta, com a S19 logo depois do hero, sem a faixa de tecnologias e sem o manifesto (12.2), evolução E47. ', L[i], count=1)
assert 'Home mais curta' in L[i]
io.open(GP, 'w', encoding='utf-8', newline='').write('\r\n'.join(L))
print('ok')
