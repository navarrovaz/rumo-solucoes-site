# v6: no hero, a faixa de clientes vira a faixa de tecnologias no estilo da Home (.tech: logo na cor oficial + nome em cinza)
import io, os, re, sys
aqui = os.path.dirname(os.path.abspath(__file__))
raiz = os.path.abspath(os.path.join(aqui, '..', '..', '..'))
logos_dir = sys.argv[1]
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
home = io.open(os.path.join(raiz, 'index.html'), encoding='utf-8').read()

def da_home(cls):
    m = re.search(r'<span class="tech %s">(<svg[^>]*>.*?</svg>)' % cls, home, re.S)
    assert m, cls
    return m.group(1)

def baixado(nome):
    t = io.open(os.path.join(logos_dir, nome + '.svg'), encoding='utf-8').read()
    d = re.search(r'<path d="([^"]+)"', t).group(1)
    assert '<script' not in t
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="%s"/></svg>' % d

ITENS = [
 ('t-n8n', 'n8n', da_home('t-n8n')),
 ('t-googledrive', 'Google Drive', baixado('googledrive')),
 ('t-json', 'JSON', baixado('json')),
 ('t-gemini', 'Gemini', da_home('t-gemini')),
 ('t-chatgpt', 'ChatGPT', baixado('openai')),
 ('t-outlook', 'Outlook', baixado('microsoftoutlook')),
 ('t-deepseek', 'DeepSeek', baixado('deepseek')),
 ('t-github', 'GitHub', baixado('github')),
 ('t-aws', 'AWS', da_home('t-aws')),
 ('t-claude', 'Claude Code', da_home('t-claude')),
 ('t-copilot', 'GitHub Copilot', baixado('githubcopilot')),
 ('t-cursor', 'Cursor', baixado('cursor')),
]
conjunto = ''.join('<span class="tech %s">%s%s</span>' % (c, svgc, n) for c, n, svgc in ITENS)

def troca(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)

troca(r'''      <p>Empresas que confiam na Rumo</p>
      <div class="marquee"><div class="track"><div class="set">''' + "''' + logos() + r'''" + '''</div><div class="set" aria-hidden="true">''' + "''' + logos(False) + r'''" + '''</div></div></div>''',
      r'''      <p>Tecnologias com que construímos os agentes</p>
      <div class="marquee" aria-label="Tecnologias"><div class="track"><div class="set">''' + conjunto + '''</div><div class="set" aria-hidden="true">''' + conjunto + '''</div></div></div>''')

# CSS do item igual ao da Home; marcas de cor oficial escura (JSON, OpenAI, GitHub, Copilot, Cursor) aparecem em branco (2.7)
troca(".hx-conf .marquee{width:100%}",
      ".hx-conf .marquee{width:100%}\n"
      ".hx-conf .track .set{gap:72px;padding-right:72px}\n"
      ".tech{display:inline-flex;align-items:center;gap:14px;color:var(--fg-subtle);font-size:var(--text-h4);font-weight:500;letter-spacing:-.015em;white-space:nowrap;transition:color var(--dur-fast) var(--ease-out)}\n"
      ".tech:hover{color:var(--fg)}\n"
      ".tech svg{width:32px;height:32px;fill:currentColor;flex:none}\n"
      ".tech.t-n8n svg{color:var(--logo-n8n)}\n.tech.t-gemini svg{color:var(--logo-gemini)}\n.tech.t-aws svg{color:var(--logo-aws)}\n.tech.t-claude svg{color:var(--logo-claude)}\n"
      ".tech.t-googledrive svg{color:var(--logo-googledrive)}\n.tech.t-outlook svg{color:var(--logo-outlook)}\n.tech.t-deepseek svg{color:var(--logo-deepseek)}\n"
      ".tech.t-json svg,.tech.t-chatgpt svg,.tech.t-github svg,.tech.t-copilot svg,.tech.t-cursor svg{color:var(--fg)}")
io.open(p, 'w', encoding='utf-8').write(s); print('ok', len(ITENS))
