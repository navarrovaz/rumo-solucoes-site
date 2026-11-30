# Home (2026-11-30, pedido do usuário, versão local):
# - o hero volta como estava: barra de pergunta com sugestões, título em display (80px) e subtítulo em lead (20px);
#   a entrelinha do título usa o token display (1.02), para não reabrir a pendência resolvida de 1.04;
# - a faixa "Stack que sustentamos e evoluímos todos os dias" (S10b) passa a mostrar o slider de profissionais
#   (os 16 perfis com emblemas de cor viva), no mesmo bloco escuro da faixa;
# - a limpeza da rede atrás do slider sai, porque o slider deixou o hero.
# Guia: as versões locais v0.8.12 (hero-wide na Home) e v0.8.13 (slider no hero) dão lugar a uma v0.8.12 única, E47.
import io, os, re, subprocess
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
H = os.path.join(raiz, 'index.html')
s = io.open(H, encoding='utf-8', newline='').read()
assert 'stack-pro' not in s, 'já aplicado'

def troca(a, b, n=1):
    global s
    for v in (a, a.replace('\n', '\r\n')):
        if s.count(v) == n:
            s = s.replace(v, b if v == a else b.replace('\n', '\r\n')); return
    raise AssertionError((a[:90], s.count(a)))

# ---------------------------------------------------------------- hero: volta a barra de pergunta e as sugestões
orig = subprocess.run(['git', 'show', 'HEAD:index.html'], cwd=raiz, capture_output=True).stdout.decode('utf-8')
m = re.search(r'<form class="ask rv-h" id="ask".*?</form>\s*<div class="suggest rv-h">.*?</div>', orig, re.S)
assert m
busca = m.group(0)
bloco = re.search(r'<div class="hx-conf hx-pro rv-h">.*?</div></div></div>\s*</div>', s, re.S)
assert bloco
itens = re.search(r'<div class="set">(.*?)</div><div class="set" aria-hidden="true">', bloco.group(0), re.S).group(1)
assert itens.count('<span class="tech">') == 16
s = s[:bloco.start()] + busca + s[bloco.end():]

# ---------------------------------------------------------------- faixa S10b: profissionais no lugar da stack
sec = re.search(r'<!-- S10b · Tecnologias -->\s*<section class="stack" aria-label="Tecnologias que operamos">.*?</section>', s, re.S)
assert sec
nova = ('<!-- S10b · Faixa de profissionais disponíveis (no lugar da faixa de tecnologias, v0.8.12): os 16 perfis do portfólio com emblemas de cor viva -->\n'
        '<section class="stack stack-pro" aria-label="Profissionais disponíveis">\n'
        '  <div class="wrap"><div class="marquee"><div class="track"><div class="set">' + itens + '</div><div class="set" aria-hidden="true">' + itens + '</div></div></div></div>\n'
        '</section>')
s = s[:sec.start()] + nova + s[sec.end():]

# ---------------------------------------------------------------- CSS
troca('.display{font-size:var(--text-hero-wide);letter-spacing:var(--text-hero-wide--letter-spacing);line-height:var(--text-hero-wide--line-height)}',
      '.display{font-size:var(--text-display);letter-spacing:var(--text-display--letter-spacing);line-height:var(--text-display--line-height)}')
troca('.hero .lead{margin-top:28px;max-width:640px;font-size:var(--text-body);line-height:var(--text-body--line-height)}', '.hero .lead{margin-top:28px;max-width:760px}')
ini = s.index('/* ---------- hero: slider de profissionais disponíveis')
fim = s.index('@media (prefers-reduced-motion:reduce){.hx-conf .track{animation:none}.hx-conf .marquee{overflow-x:auto}}', ini)
fim = s.index('\n', fim) + 1
s = s[:ini] + ('/* ---------- faixa de profissionais disponíveis no lugar da faixa de tecnologias (2026-11-30, v0.8.12): mesmo bloco, ritmo mais calmo para nomes longos ---------- */\n'
               '.stack-pro .track{animation-duration:calc(var(--dur-cinematic) * 70)}\n'
               '.stack-pro .tech{white-space:nowrap}\n'
               '@media (max-width:640px){.stack-pro .tech{height:72px;padding:0 28px}}\n') + s[fim:]

# ---------------------------------------------------------------- JS: entrada da barra de pergunta e rede sem a área do slider
troca("    .from('.hero .hx-conf', { y: 24, opacity: 0, duration: .75 }, '-=.6')",
      "    .from('.hero .ask', { y: 24, opacity: 0, duration: .75 }, '-=.6')\n    .from('.hero .suggest', { y: 16, opacity: 0, duration: .75 }, '-=.6')")
a = s.index("    // área do slider de profissionais, com folga: ali a rede não desenha nada (2026-11-30)")
b = s.index("    }\n", s.index("edges = edges.filter(", a)) if "    }\n" in s[a:a+2000] else s.index("    }\r\n", s.index("edges = edges.filter(", a))
b = s.index('\n', b) + 1
s = s[:a] + s[b:]
troca("const n = nodes[i], [x,y] = P[i]; if (n.off) continue; const near", "const n = nodes[i], [x,y] = P[i]; const near")
troca("      if (nodes[i].off) continue;\n", "")
assert 'n.off' not in s and 'nodes[i].off' not in s and 'hx-conf' not in s
io.open(H, 'w', encoding='utf-8', newline='').write(s)

# ---------------------------------------------------------------- guia
GP = os.path.join(raiz, 'design-system', 'design-system-site.md')
t = io.open(GP, encoding='utf-8', newline='').read()
L = re.split(r'\r?\n', t)
def sub_linha(prefixo, f):
    k = [i for i, l in enumerate(L) if l.startswith(prefixo)]
    assert len(k) == 1, (prefixo, len(k)); L[k[0]] = f(L[k[0]])
sub_linha('> **Status:** v0.8.13', lambda l: re.sub(r'^> \*\*Status:\*\* v0\.8\.13 de .*?E48\. v0\.8\.12 de .*?E47\. ',
    '> **Status:** v0.8.12 de 2026-11-30: a faixa de tecnologias da Home dá lugar a um slider dos profissionais disponíveis, com emblemas de cor viva na paleta `dm-*` (2.12, 12.2), evolução E47. ', l))
sub_linha('**Também na Home [v0.8.13]:**', lambda l: '**Também na Home [v0.8.12]:** a paleta `dm-*` vale ainda para os emblemas da faixa de profissionais disponíveis da Home, logo abaixo do hero (16 perfis do portfólio de especialistas, cada um com uma cor viva), que ocupa o bloco da antiga faixa de tecnologias (E47).')
sub_linha('| `display` |', lambda l: l.replace('. Desde a v0.8.12, a Home e Softwares e Aplicativos usam `hero-wide` no hero (E47)', ''))
sub_linha('| `hero-wide` [v0.8.9] |', lambda l: l.replace('. Desde a v0.8.12, também o título do hero da Home (E47)', ''))
sub_linha('| 2 | S10b Faixa de tecnologias [v0.5] |', lambda l: '| 2 | S10b Faixa de profissionais [v0.8.12] | Os 16 perfis do portfólio de especialistas (`rumo-cowork/knowledge/rumo.md`, 5.1) em marquee, no mesmo bloco escuro da antiga faixa de tecnologias, cada um com um emblema de cor viva da paleta `dm-*` (2.12, E47) |')
L = [l for l in L if not (l.startswith('| E47 |') or l.startswith('| E48 |'))]
k = [i for i, l in enumerate(L) if l.startswith('| E46 |')][0]
while k + 1 < len(L) and L[k + 1].strip() == '': del L[k + 1]
L.insert(k + 1, '| E47 | Faixa de profissionais na Home [v0.8.12] | Faixa de tecnologias (S10b) logo abaixo do hero da Home, com os logos da stack | '
                'Os 16 perfis do portfólio de especialistas com emblemas de cor viva (`dm-*`), no mesmo bloco escuro da faixa; o hero segue com a barra de pergunta, o título em `display` e o subtítulo em `lead` | Pedido do usuário em 2026-11-30 (saída B, a mesma escolha que liberou a paleta na Home) |')
io.open(GP, 'w', encoding='utf-8', newline='').write('\r\n'.join(L))
assert 'v0.8.13' not in '\r\n'.join(L) and 'E48' not in '\r\n'.join(L)

def versao(rel, a, b):
    p = os.path.join(raiz, rel); x = io.open(p, encoding='utf-8', newline='').read()
    assert x.count(a) == 1, (rel, a); io.open(p, 'w', encoding='utf-8', newline='').write(x.replace(a, b))
for rel in ['index.html', 'servicos/inteligencia-artificial/index.html', 'servicos/terceirizacao/index.html', 'servicos/softwares-e-aplicativos/index.html',
            '.claude/fontes-paginas/ia/montar.py', '.claude/fontes-paginas/terceirizacao/modelo.html', '.claude/fontes-paginas/software/montar.py']:
    versao(rel, 'design system v0.8.13', 'design system v0.8.12')
versao('README.md', 'design system do site (v0.8.13)', 'design system do site (v0.8.12)')
print('ok')
