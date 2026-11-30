# Home (2026-11-30, pedido do usuário, versão local): padroniza o hero pela página Softwares e Aplicativos.
# - subtítulo do hero no tamanho do subtítulo de Softwares (body, 17px), acompanhando a redução do título;
# - a barra de pergunta e as sugestões saem; no lugar entra um slider com a mesma composição do slider de segmentos
#   de Softwares (container escuro, itens de 88px com divisórias, bordas esmaecidas), mostrando os 16 perfis do
#   portfólio de especialistas (rumo.md 5.1), cada um com um emblema de cor viva da paleta dm-* (2.12, saída B);
# - a rede animada do fundo deixa de desenhar nós, ligações e rótulos onde o slider fica.
# Guia v0.8.13, E48.
import io, os, re
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

def editar(rel, pares, regex=False):
    p = os.path.join(raiz, rel); s = io.open(p, encoding='utf-8', newline='').read()
    crlf = '\r\n' in s
    for a, b in pares:
        if crlf and not regex: a, b = a.replace('\n', '\r\n'), b.replace('\n', '\r\n')
        assert s.count(a) == 1, (rel, a[:90], s.count(a))
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)

H = os.path.join(raiz, 'index.html')
s = io.open(H, encoding='utf-8', newline='').read()
assert 'hx-pro' not in s, 'já aplicado'

# ---------------------------------------------------------------- emblemas (24 × 24): fundo da cor a 18% e o desenho na cor cheia
C = {'azul': '#0A77D6', 'indigo': '#6366F1', 'teal': '#14B8A6', 'verde': '#10B981', 'roxo': '#820AD1', 'rosa': '#E11D48', 'ambar': '#F59E0B'}
G = {
 'codigo': '<path d="m9.5 8.5-3.5 3.5 3.5 3.5M14.5 8.5l3.5 3.5-3.5 3.5"/>',
 'camadas': '<path d="m12 5.5 6.5 3.2L12 12 5.5 8.7z"/><path d="m5.5 12 6.5 3.3 6.5-3.3"/><path d="m5.5 15.3 6.5 3.2 6.5-3.2"/>',
 'celular': '<rect x="8.5" y="5" width="7" height="14" rx="1.6"/><path d="M11 16.5h2"/>',
 'navegador': '<rect x="5" y="6" width="14" height="12" rx="1.6"/><path d="M5 9.5h14"/><path d="M7.5 7.8h.01"/>',
 'servidor': '<rect x="6" y="5.5" width="12" height="5" rx="1.2"/><rect x="6" y="13.5" width="12" height="5" rx="1.2"/><path d="M8.5 8h.01M8.5 16h.01"/>',
 'robo': '<rect x="6.5" y="9" width="11" height="8.5" rx="2"/><path d="M12 6.5V9M10 13h.01M14 13h.01"/><circle cx="12" cy="5.6" r="1"/>',
 'fluxo': '<rect x="5" y="5" width="5" height="5" rx="1"/><rect x="14" y="14" width="5" height="5" rx="1"/><path d="M7.5 10v4.5H14"/>',
 'qa': '<circle cx="12" cy="12" r="6.5"/><path d="m9 12.2 2.1 2.1 4-4.2"/>',
 'barras': '<path d="M7 17.5v-4M12 17.5v-10M17 17.5v-7"/>',
 'gantt': '<path d="M6 8h7M9 12h9M6 16h5"/>',
 'ciclo': '<path d="M17 9.5a5.5 5.5 0 0 0-9.6-1.8M7 14.5a5.5 5.5 0 0 0 9.6 1.8"/><path d="M7.2 5v2.9h2.9M16.8 19v-2.9h-2.9"/>',
 'alvo': '<circle cx="12" cy="12" r="6.3"/><circle cx="12" cy="12" r="2.6"/>',
 'rede': '<circle cx="12" cy="7" r="1.8"/><circle cx="7" cy="16.5" r="1.8"/><circle cx="17" cy="16.5" r="1.8"/><path d="M11 8.6 8 15M13 8.6l3 6.4M8.8 16.5h6.4"/>',
 'nuvem': '<path d="M8.6 17h7.3a3.1 3.1 0 0 0 .4-6.2 4.3 4.3 0 0 0-8.3 1A2.7 2.7 0 0 0 8.6 17z"/>',
 'suporte': '<path d="M6.5 14v-2a5.5 5.5 0 0 1 11 0v2"/><rect x="5.5" y="13" width="3" height="4.5" rx="1"/><rect x="15.5" y="13" width="3" height="4.5" rx="1"/>',
 'banco': '<ellipse cx="12" cy="7.5" rx="5.5" ry="2"/><path d="M6.5 7.5v9c0 1.1 2.5 2 5.5 2s5.5-.9 5.5-2v-9M6.5 12c0 1.1 2.5 2 5.5 2s5.5-.9 5.5-2"/>',
}
PERFIS = [  # rumo.md 5.1, portfólio de especialistas (Desenvolvimento, Análise, Gestão, Infraestrutura)
 ('Engenheiro de Software', 'codigo', 'azul'), ('Arquiteto de Software', 'camadas', 'indigo'), ('Desenvolvedor Mobile', 'celular', 'teal'),
 ('Desenvolvedor Front-end', 'navegador', 'ambar'), ('Desenvolvedor Back-end', 'servidor', 'verde'), ('Desenvolvedor de RPA', 'robo', 'roxo'),
 ('Analista de Sistemas', 'fluxo', 'azul'), ('Analista de Testes (QA)', 'qa', 'verde'), ('Analista de BI', 'barras', 'ambar'),
 ('Gerente de Projetos', 'gantt', 'indigo'), ('Scrum Master', 'ciclo', 'teal'), ('Agile Coach', 'alvo', 'rosa'),
 ('Administrador de Redes', 'rede', 'azul'), ('Especialista em Cloud', 'nuvem', 'roxo'), ('Suporte Técnico', 'suporte', 'ambar'), ('DBA', 'banco', 'verde'),
]
def emblema(g, cor):
    c = C[cor]
    return ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="%s" fill-opacity=".18"/>'
            '<g fill="none" stroke="%s" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">%s</g></svg>') % (c, c, G[g])
itens = ''.join('<span class="tech">%s%s</span>' % (emblema(g, cor), n) for n, g, cor in PERFIS)
slider = ('<div class="hx-conf hx-pro rv-h">\n      <div class="marquee" role="region" aria-label="Profissionais disponíveis"><div class="track">'
          '<div class="set">' + itens + '</div><div class="set" aria-hidden="true">' + itens + '</div></div></div>\n    </div>')

# ---------------------------------------------------------------- marcação: a barra de pergunta e as sugestões dão lugar ao slider
pat = re.compile(r'<form class="ask rv-h" id="ask".*?</form>\s*<div class="suggest rv-h">.*?</div>', re.S)
assert len(pat.findall(s)) == 1
s = pat.sub(lambda m: slider, s)

# ---------------------------------------------------------------- CSS
def troca(a, b):
    global s
    if '\r\n' in s: a, b = a.replace('\n', '\r\n'), b.replace('\n', '\r\n')
    assert s.count(a) == 1, (a[:90], s.count(a))
    s = s.replace(a, b)
troca('.hero .lead{margin-top:28px;max-width:760px}', '.hero .lead{margin-top:28px;max-width:640px;font-size:var(--text-body);line-height:var(--text-body--line-height)}')
css = '''
/* ---------- hero: slider de profissionais disponíveis, com a composição do slider de segmentos de Softwares e Aplicativos (2026-11-30, v0.8.13) ---------- */
.hero .hx-conf{margin-top:56px;width:100%}
.hx-conf .marquee{position:relative;width:100%;overflow:hidden;border-radius:var(--radius-lg);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08),0 24px 48px -24px rgba(5,5,5,.9);-webkit-mask-image:none;mask-image:none}
.hx-conf .marquee::before,.hx-conf .marquee::after{content:"";position:absolute;top:0;bottom:0;width:120px;z-index:1;pointer-events:none}
.hx-conf .marquee::before{left:0;background:linear-gradient(90deg,var(--color-ink-950),rgba(5,5,5,0));border-radius:var(--radius-lg) 0 0 var(--radius-lg)}
.hx-conf .marquee::after{right:0;background:linear-gradient(270deg,var(--color-ink-950),rgba(5,5,5,0));border-radius:0 var(--radius-lg) var(--radius-lg) 0}
.hx-conf .track{display:flex;width:max-content;animation:marquee calc(var(--dur-cinematic) * 70) linear infinite}
.hx-conf .marquee:hover .track{animation-play-state:paused}
.hx-conf .track .set{display:flex;align-items:center;gap:0;padding-right:0}
.hx-conf .tech{height:88px;padding:0 44px;white-space:nowrap;box-shadow:inset -1px 0 0 rgba(255,255,255,.1)}
@media (max-width:640px){.hx-conf .tech{height:72px;padding:0 28px}.hx-conf .marquee::before,.hx-conf .marquee::after{width:56px}}
@media (prefers-reduced-motion:reduce){.hx-conf .track{animation:none}.hx-conf .marquee{overflow-x:auto}}
'''
troca('</style></head>', css + '</style></head>')

# ---------------------------------------------------------------- JS: barra de pergunta só roda se existir; entrada do slider no lugar da barra
troca("  const form = $('#ask'), input = $('#askInput'), caret = $('#caret');\n", "  const form = $('#ask'), input = $('#askInput'), caret = $('#caret');\n  if (!form) return;\n")
troca("    .from('.hero .ask', { y: 24, opacity: 0, duration: .75 }, '-=.6')\n    .from('.hero .suggest', { y: 16, opacity: 0, duration: .75 }, '-=.6')",
      "    .from('.hero .hx-conf', { y: 24, opacity: 0, duration: .75 }, '-=.6')")

# rede viva: nós, ligações e rótulos não passam por trás do slider
troca("    ROUTES.forEach(([p,q]) => edges.push([p, q, 2]));\n  }",
      "    ROUTES.forEach(([p,q]) => edges.push([p, q, 2]));\n"
      "    // área do slider de profissionais, com folga: ali a rede não desenha nada (2026-11-30)\n"
      "    const sl = $('.hero .hx-conf');\n"
      "    if (sl){ const b = sl.getBoundingClientRect(); const x0 = b.left - rect.left - 48, x1 = b.right - rect.left + 48, y0 = b.top - rect.top - 56, y1 = b.bottom - rect.top + 56;\n"
      "      const dentro = (x, y) => x > x0 && x < x1 && y > y0 && y < y1;\n"
      "      nodes.forEach(n => { n.off = dentro(n.x, n.y); });\n"
      "      edges = edges.filter(([i, j]) => { const a = nodes[i], c = nodes[j]; if (a.off || c.off) return false; for (let k = 0; k <= 16; k++){ const u = k/16; if (dentro(a.x + (c.x-a.x)*u, a.y + (c.y-a.y)*u)) return false; } return true; });\n"
      "    }\n  }")
troca("      const n = nodes[i], [x,y] = P[i]; const near", "      const n = nodes[i], [x,y] = P[i]; if (n.off) continue; const near")
troca("      const [x,y] = P[i]; const d = Math.hypot(mouse.x-x, mouse.y-y); if (d < hd){ hd = d; hv = i; }",
      "      if (nodes[i].off) continue;\n      const [x,y] = P[i]; const d = Math.hypot(mouse.x-x, mouse.y-y); if (d < hd){ hd = d; hv = i; }")
io.open(H, 'w', encoding='utf-8', newline='').write(s)

# ---------------------------------------------------------------- guia v0.8.13, E48
G2 = 'design-system/design-system-site.md'
p = os.path.join(raiz, G2); t = io.open(p, encoding='utf-8', newline='').read()
a = '### 2.12 Demonstrações interativas e selos de segmentos (Softwares e Aplicativos) [v0.8.10]\n'
if '\r\n' in t: a = a.replace('\n', '\r\n')
assert t.count(a) == 1
nl = '\r\n' if '\r\n' in t else '\n'
t = t.replace(a, a + nl + '**Também na Home [v0.8.13]:** a paleta `dm-*` vale ainda para os emblemas do slider de profissionais disponíveis no hero da Home (16 perfis do portfólio de especialistas, cada um com uma cor viva), que tem a mesma composição do slider de segmentos e substitui a barra de pergunta (E48).' + nl)
a = '> **Status:** v0.8.12 de 2026-11-30:'
assert t.count(a) == 1
t = t.replace(a, '> **Status:** v0.8.13 de 2026-11-30: hero da Home com o subtítulo no tamanho do de Softwares e um slider de profissionais com emblemas na paleta `dm-*` no lugar da barra de pergunta (2.12), evolução E48. v0.8.12 de 2026-11-30:')
i = t.index('| E47 |'); j = t.index(nl, i)
t = t[:j] + (nl + '| E48 | Slider de profissionais no hero da Home [v0.8.13] | Barra de pergunta com sugestões; subtítulo do hero em `lead` (20px); paleta `dm-*` só na página de Softwares | '
             'Slider com a composição do de segmentos de Softwares, mostrando os 16 perfis do portfólio com emblemas de cor viva (`dm-*`); subtítulo em `body` (17px), como o do hero de Softwares; a rede animada não desenha atrás do slider | Pedido do usuário em 2026-11-30 (saída B) |') + t[j:]
io.open(p, 'w', encoding='utf-8', newline='').write(t)

for rel in ['index.html', 'servicos/inteligencia-artificial/index.html', 'servicos/terceirizacao/index.html', 'servicos/softwares-e-aplicativos/index.html',
            '.claude/fontes-paginas/ia/montar.py', '.claude/fontes-paginas/terceirizacao/modelo.html', '.claude/fontes-paginas/software/montar.py']:
    editar(rel, [('design system v0.8.12', 'design system v0.8.13')])
editar('README.md', [('design system do site (v0.8.12)', 'design system do site (v0.8.13)')])
print('ok')
