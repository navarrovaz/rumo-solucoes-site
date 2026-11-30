# Monta .claude/fontes-paginas/software/modelo.html: Softwares e Aplicativos na blocagem do getsluice.framer.website
# (esboço de 11 blocos aprovado pelo usuário em 2026-11-29; FAQ no padrão S13 do site, saída A), no preto da Rumo,
# com o laranja da referência trocado pelo ciano. Fatos só de rumo-cowork/knowledge/rumo.md.
#   python montar.py   e depois   node gerar.mjs <raiz>
# Base: cabeça, CSS comum, menu, rodapé e JS comum vêm do modelo da página de IA.
# Versões anteriores: backups/2026-11-29-indicadores/ (foto) e backups/2026-11-29-ledgerly/.
import io, os, re, html
aqui = os.path.dirname(os.path.abspath(__file__))
raiz = os.path.abspath(os.path.join(aqui, '..', '..', '..'))
T = io.open(os.path.join(aqui, '..', 'ia', 'modelo.html'), encoding='utf-8').read()
HOME = io.open(os.path.join(raiz, 'index.html'), encoding='utf-8').read()

def troca(s, a, b):
    assert s.count(a) == 1, (a[:80], s.count(a))
    return s.replace(a, b)

def svg(d, cls='ico'):
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, d)
SETA = svg('<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>')
CHK = svg('<path d="M20 6 9 17l-5-5"/>')
PM = '<span class="pm" aria-hidden="true">' + svg('<path d="M12 5v14"/><path d="M5 12h14"/>') + '</span>'
esc = lambda t: html.escape(t, quote=False)
ICONE = '<svg class="ml-i" viewBox="0 0 13 13" aria-hidden="true"><path class="a" d="M0 0h3v3H0zM10 0h3v3h-3zM5 5h3v3H5zM0 10h3v3H0zM10 10h3v3h-3z"/><path class="b" d="M5 0h3v3H5zM0 5h3v3H0zM10 5h3v3h-3zM5 10h3v3H5z"/></svg>'
ml = lambda t: '<span class="ml">' + ICONE + t + '</span>'
def cab(iid, rot, tit, ac, txt):
    return ('<div class="sh"><div class="sh-t rv">' + ml(rot) + '<h2 class="h2" id="%s">%s <span class="ac">%s</span></h2></div><p class="sh-p rv">%s</p></div>') % (iid, tit, ac, txt)

# ------------------------------------------------------------------ cabeça
T = troca(T, '<title>Inteligência Artificial · Rumo Soluções</title>', '<title>Softwares e Aplicativos · Rumo Soluções</title>')
T = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Sistemas sob medida, aplicativos iOS e Android, remodelagem de sistemas legados e integrações entre sistemas, do diagnóstico à sustentação.">', T, count=1)
T = re.sub(r'/\* Inteligência Artificial \(Rumo AI\):[^\n]*\*/', '/* Softwares e Aplicativos: blocagem de referência getsluice.framer.website no preto da Rumo, com o laranja trocado pelo ciano (2.5) e o fluxo de pixels parente da ampulheta da Home (S19), grid de 12 colunas do .wrap (1440px). Valores em design-system/tokens.css · design system v0.8.13 */', T, count=1)

# ------------------------------------------------------------------ 01 · hero: faixa de pixels em gravata, título, botões e subtítulo; logos
CLI9 = [('mercantil', 'Banco Mercantil'), ('santander', 'Santander'), ('bs2', 'Banco BS2'), ('ole-consignado', 'Olé Consignado'), ('mrv', 'MRV Engenharia'),
        ('hexagon', 'Hexagon'), ('grupo-barigui', 'Grupo Barigui'), ('carbel', 'Carbel'), ('augusto-cury', 'Augusto Cury')]
logos = lambda esc_: ''.join('<li%s><img src="../../assets/clientes/%s.png" width="155" height="36" alt="%s" loading="lazy"></li>' % (' aria-hidden="true"' if esc_ else '', c, '' if esc_ else n) for c, n in CLI9)
hero = r"""<!-- S02 · Hero de página interna (referência Sluice): faixa de pixels em gravata de ponta a ponta, título largo, botões à esquerda e subtítulo à direita, logos embaixo -->
<section class="sh-hero" id="hero" aria-labelledby="hT">
  <canvas class="px-gr" id="pxHero" aria-hidden="true"></canvas>
  <div class="wrap">
    <span class="ml rv">""" + ICONE + r"""Desde 1997, do mainframe à nuvem</span>
    <div class="hx-bl">
    <h1 class="hx-h rv" id="hT"><span>Projetos sob medida, remodelagem de legados</span> <span>e integração de <em class="ac">serviços.</em></span></h1>
    <div class="hx-pe">
      <div class="hx-acts rv"><a class="btn btn-primary btn-luz lg" href="#contato">Solicitar proposta """ + SETA + r"""</a><a class="btn btn-secondary lg" href="mailto:comercial@rumosolucoes.com?subject=Softwares%20e%20aplicativos">Fale com um especialista</a></div>
      <p class="hx-p rv">Desenvolvemos sistemas e aplicativos totalmente sob medida, modernizamos tecnologias legadas e integramos plataformas para impulsionar a eficiência e a evolução do seu negócio.</p>
    </div>
    </div>
  </div>
  <div class="hx-cli" role="region" aria-labelledby="clT">
    <div class="wrap hx-cli-in"><span class="cli-lb" id="clT">Empresas que confiam na Rumo</span><div class="mq"><ul class="mq-t">""" + logos(False) + logos(True) + r"""</ul></div></div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 02 · como funciona: entradas, desenvolvimento e entregas, com pixels correndo nas linhas
SRC = [('ERP', 'gestão'), ('CRM', 'relacionamento'), ('Legado COBOL', 'mainframe'), ('Banco DB2', 'dados'), ('APIs de parceiros', 'integrações')]
DST = [('App iOS', 'nativo ou híbrido'), ('App Android', 'nativo ou híbrido'), ('Portal web', 'qualquer navegador'), ('Painel de gestão', 'dados em tempo real'), ('APIs publicadas', 'microsserviços')]
ANOT = [('a1', 'arquitetura', 'definida no diagnóstico'), ('a2', 'integração contínua', 'a cada entrega'), ('a3', 'testes', 'QA no time')]
li_ = lambda xs: ''.join('<li><b>%s</b><span>%s</span></li>' % x for x in xs)
fluxo = r"""<!-- S05 · Narrativa (referência Sluice: três estágios, entradas à esquerda, processamento no meio e saídas à direita, com pixels correndo nas linhas) -->
<section class="sec pp-s" id="como-funciona" aria-labelledby="ppT">
  <div class="wrap">
    """ + cab('ppT', 'Como funciona', 'Três etapas.', 'Um parceiro só.', 'Do sistema que a sua empresa já tem ao produto no ar. Cada etapa é planejada, testada e acompanhada.') + r"""
    <div class="pp-w rv">
      <div class="pp-cab"><span><em>01</em>Diagnóstico</span><span><em>02</em>Desenvolvimento</span><span><em>03</em>Entrega</span></div>
      <div class="pp-area" id="ppArea">
        <canvas class="pp-cv" id="ppCv" aria-hidden="true"></canvas>
        <ul class="pp-src" aria-label="O que a sua empresa já tem">""" + li_(SRC) + r"""</ul>
        <div class="pp-mid"><span class="pp-band" aria-hidden="true"></span>""" + ''.join('<span class="pp-an %s"><b>%s</b>%s</span>' % a for a in ANOT) + r"""</div>
        <ul class="pp-dst" aria-label="O que a Rumo entrega">""" + li_(DST) + r"""</ul>
      </div>
      <div class="pp-rod"><div><b>Diagnóstico</b><span>sem custo, antes da proposta</span></div><div><b>Entrega contínua</b><span>desenvolvimento iterativo</span></div><div><b>Suporte 24/7</b><span>monitoramento preventivo</span></div></div>
    </div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 03 · legado: três passos e as trilhas Legado / Rumo / Nuvem, interativas
MODS = [('PEDIDOS', 'api/pedidos'), ('CLIENTES', 'api/clientes'), ('FATURAMENTO', 'api/faturamento'), ('ESTOQUE', 'api/estoque')]
PASSOS = [('Mapeamos o legado', 'O diagnóstico identifica os gargalos de arquitetura e os riscos do sistema atual.'),
          ('Refatoramos e conectamos', 'O código é modernizado e integrado por microsserviços e APIs.'),
          ('O módulo novo entra no ar', 'Na nuvem nativa, pronto para evoluir com o negócio.')]
legado = r"""<!-- S10 · Diferenciais (referência Sluice: três passos e trilhas interativas): do legado ao moderno -->
<section class="sec lm-s" id="legado" aria-labelledby="lmT">
  <div class="wrap">
    """ + cab('lmT', 'Legado', 'Do COBOL à nuvem,', 'sem recomeçar do zero.', 'Modernizamos e refatoramos sistemas legados, da linguagem de mainframe à nuvem nativa e aos microsserviços.') + r"""
    <ol class="lm-st rv">""" + ''.join('<li><span class="lm-n">%d</span><div><b>%s</b><p>%s</p></div></li>' % (k + 1, t, d) for k, (t, d) in enumerate(PASSOS)) + r"""</ol>
    <div class="lm rv">
      <div class="lm-pista" id="lmP">
        <svg class="lm-svg" aria-hidden="true"><path id="lmPath" pathLength="1"/></svg>
        <div class="lm-row"><span class="lm-lb">Legado<em>COBOL · DB2</em></span><div class="lm-cel lm-leg">""" + ''.join('<span class="lm-ch" data-k="%d">%s<em>COBOL</em></span>' % (k, m) for k, (m, _) in enumerate(MODS)) + r"""</div></div>
        <div class="lm-row"><span class="lm-lb">Rumo<em>refatoração e testes</em></span><div class="lm-cel"><div class="lm-box" id="lmBox" aria-live="polite">Pronto para migrar o primeiro módulo</div></div></div>
        <div class="lm-row"><span class="lm-lb">Nuvem<em>microsserviços e APIs</em></span><div class="lm-cel lm-nv">""" + ''.join('<span class="lm-ch nv" data-k="%d">%s<em>no ar</em></span>' % (k, a) for k, (_, a) in enumerate(MODS)) + r"""</div></div>
      </div>
      <div class="lm-rod"><p class="lm-ct"><b id="lmA">0</b> na nuvem <i>·</i> <b id="lmB">4</b> no legado</p><div class="lm-bts"><button class="btn btn-secondary sm" type="button" id="lmRe">Recomeçar</button><button class="btn btn-primary sm" type="button" id="lmGo">Migrar o próximo módulo</button></div></div>
      <p class="lm-dica">Ilustração. Clique e veja um módulo por vez sair do legado.</p>
    </div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 04 · o que desenvolvemos: bento 7 + 5 / 5 + 7 com mini interfaces
cel_ = lambda so: ('<div class="bc-cel"><span class="bc-so">%s</span><div class="bc-ct"><span class="sk w6"></span><span class="bc-hero"></span><span class="sk w8"></span><span class="sk w5"></span><div class="bc-cg"><span></span><span></span></div></div></div>' % so)
il_app = '<div class="bc-il il-app">' + cel_('iOS') + cel_('Android') + '</div>'
ROWS = [('id', 'número', ''), ('cliente', 'texto', ''), ('total', 'moeda', ''), ('status', 'lista', ''), ('desconto', 'moeda', ' nv')]
il_web = ('<div class="bc-il il-web"><div class="bc-tb"><div class="bc-tt"><span>portal · pedidos</span><em>v12</em></div>'
          + ''.join('<div class="bc-tr%s"><i>%s</i><span>%s</span><em>%s</em></div>' % (c, '+' if c else '', n, t) for n, t, c in ROWS)
          + '<div class="bc-tn"><i></i>campo novo publicado na versão 12</div></div></div>')
NOS = [('ERP', 16, 22), ('CRM', 84, 22), ('APIs', 12, 76), ('Legado', 88, 76), ('Nuvem', 50, 94)]
il_int = ('<div class="bc-il il-int"><svg class="bc-hub" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">' + ''.join('<path class="fio" pathLength="1" d="M50 46 L%d %d"/>' % (x, y) for _, x, y in NOS) + '</svg>'
          + '<span class="bc-no c">' + svg('<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>') + '</span>'
          + ''.join('<span class="bc-no" style="left:%d%%;top:%d%%">%s</span>' % (x, y, n) for n, x, y in NOS) + '</div>')
il_sus = ('<div class="bc-il il-sus"><div class="bc-ch"><div class="bc-cht"><b># sustentação</b><span>monitoramento 24/7</span></div>'
          '<div class="bc-msg"><span class="bc-av">R</span><div><p class="bc-q"><b>Monitoramento</b><em>02:14</em></p><p>Lentidão detectada no módulo Pedidos. Time de plantão acionado.</p><pre class="bc-df"><i class="m">- tempo de resposta  2,8 s</i>\n<i class="p">+ tempo de resposta  0,3 s</i></pre><p class="bc-bt"><span>Ver diagnóstico</span></p></div></div>'
          '<div class="bc-msg"><span class="bc-av">R</span><div><p class="bc-q"><b>Monitoramento</b><em>02:31</em></p><p>Resolvido. Operação normalizada.</p></div></div></div></div>')
BENTO = [('', 'Aplicativos iOS e Android', 'Nativos ou híbridos, projetados para performance, segurança e uma boa experiência de uso.', il_app),
         (' n', 'Sistemas web e portais', 'Portais corporativos e sistemas web que evoluem com o negócio.', il_web),
         (' n', 'Integrações e APIs', 'Integrações complexas entre sistemas, microsserviços e APIs.', il_int),
         ('', 'Sustentação 24/7', 'Suporte técnico especializado, com monitoramento preventivo e SLAs rígidos.', il_sus)]
bento = r"""<!-- S04 · Serviços (referência Sluice: plataforma em bento 7 + 5 / 5 + 7, cada card com uma mini interface) -->
<section class="sec bc-s" id="servicos" aria-labelledby="bcT">
  <div class="wrap">
    """ + cab('bcT', 'O que desenvolvemos', 'Feito para sistemas de', 'missão crítica.', 'Do aplicativo ao sistema crítico: desenvolvemos, integramos e sustentamos as soluções que movimentam o seu negócio.') + r"""
    <div class="bc-g">""" + ''.join('<article class="bc lg-c%s rv"><div class="bc-tx"><h3>%s</h3><p>%s</p></div>%s</article>' % b for b in BENTO) + r"""</div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 05 · contador em pixels
contador = r"""<!-- S16 · Números (referência Sluice: número grande desenhado em pontos e uma linha de indicadores) -->
<section class="sec pc-s" id="numeros" aria-labelledby="pcT">
  <div class="wrap">
    <p class="pc-lb rv" id="pcT"><span class="pc-dot" aria-hidden="true"></span>demandas técnicas entregues com SLA de missão crítica</p>
    <div class="pc rv"><canvas class="pc-cv" id="pcCv" aria-hidden="true"></canvas><span class="pc-sr">Mais de 70.000</span></div>
    <ul class="pc-ind rv"><li><span>taxa de erro</span><b>&lt; 2%</b></li><li><span>especialistas seniores</span><b>70+</b></li><li><span>nota no Google</span><b>5.0</b></li></ul>
  </div>
</section>

"""

# ------------------------------------------------------------------ 06 · desenvolvimento: texto e abas de linguagem à esquerda; editor e terminal à direita
def hl(code, kws):
    pat = re.compile(r'("[^"]*")|(@\w+|\[\w+(?:\("[^"]*"\))?\])|(\b(?:%s)\b)' % '|'.join(kws))
    out, last = '', 0
    for m in pat.finditer(code):
        out += esc(code[last:m.start()])
        if m.group(1): out += '<i class="tk-s">%s</i>' % esc(m.group(1))
        elif m.group(2): out += '<i class="tk-a">%s</i>' % esc(m.group(2))
        else: out += '<i class="tk-k">%s</i>' % esc(m.group(3))
        last = m.end()
    return out + esc(code[last:])
COD = [('java', 'Java', 'PedidoController.java', ['public', 'class', 'return', 'Long'],
        '@RestController\n@RequestMapping("/pedidos")\npublic class PedidoController {\n\n  @GetMapping("/{id}")\n  public Pedido buscar(@PathVariable Long id) {\n    return servico.buscar(id);\n  }\n}'),
       ('net', '.NET', 'PedidosController.cs', ['public', 'class', 'long'],
        '[ApiController]\n[Route("pedidos")]\npublic class PedidosController : ControllerBase\n{\n  [HttpGet("{id}")]\n  public Pedido Buscar(long id)\n    => _servico.Buscar(id);\n}'),
       ('py', 'Python', 'pedidos.py', ['def', 'return', 'int'],
        '@app.get("/pedidos/{id}")\ndef buscar(id: int) -> Pedido:\n    return servico.buscar(id)'),
       ('react', 'React', 'Pedido.tsx', ['export', 'function', 'const', 'return'],
        'export function Pedido({ id }) {\n  const pedido = usePedido(id);\n  return (\n    <Card titulo={pedido.numero}\n          status={pedido.status} />\n  );\n}'),
       ('cobol', 'COBOL', 'PEDIDOS.cbl', ['PROCEDURE', 'DIVISION', 'PERFORM', 'MOVE', 'TO', 'STOP', 'RUN'],
        '       PROCEDURE DIVISION.\n           PERFORM BUSCA-PEDIDO.\n           MOVE WS-TOTAL TO SAIDA.\n           STOP RUN.')]
abas = ''.join('<button class="dv-ab" type="button" role="tab" id="dvT%d" aria-controls="dvC" aria-selected="%s" data-k="%d">%s</button>' % (k, 'true' if k == 0 else 'false', k, n) for k, (_, n, _, _, _) in enumerate(COD))
codigos = ''.join('<pre class="dv-pre" data-k="%d" data-f="%s"%s><code>%s</code></pre>' % (k, f, '' if k == 0 else ' hidden', hl(c, kw)) for k, (_, _, f, kw, c) in enumerate(COD))
TERM = ['$ git push origin main', '→ pipeline de integração contínua', '✓ 128 testes passaram', '✓ build concluído', '✓ publicado em produção']
dev = r"""<!-- S04 · Serviços (referência Sluice: developer first, texto e abas à esquerda; editor e terminal sobrepostos à direita): squads -->
<section class="sec dv-s" id="squads" aria-labelledby="dvH">
  <div class="wrap dv-g">
    <div class="dv-tx">
      <div class="rv">""" + ml('Desenvolvimento') + r"""<h2 class="h2" id="dvH">Squads completos, <span class="ac">do código ao deploy.</span></h2></div>
      <p class="rv">Equipes multidisciplinares, com SM, PO, devs front e back, QA e DevOps, integração e entrega contínuas e desenvolvimento iterativo.</p>
      <div class="dv-abs rv" role="tablist" aria-label="Linguagem do exemplo">""" + abas + r"""</div>
    </div>
    <div class="dv-vis rv">
      <div class="dv-ed"><div class="dv-bar"><i></i><i></i><i></i><span id="dvF">PedidoController.java</span></div><div class="dv-c" id="dvC" role="tabpanel" aria-label="Código de exemplo">""" + codigos + r"""</div></div>
      <div class="dv-tm" aria-hidden="true"><div class="dv-bar"><i></i><i></i><i></i><span>terminal</span></div><pre class="dv-tl" id="dvTl" data-l='""" + '|'.join(TERM) + r"""'>""" + '\n'.join(TERM) + r"""</pre></div>
    </div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 07 · tecnologias: filtros e grade de cards
def logo_h(cls):
    m = re.search(r'<span class="tech t-%s">(<svg.*?</svg>)' % cls, HOME, re.S)
    assert m, cls
    return m.group(1)
GL = {'term': '<path d="m4 17 6-6-6-6"/><path d="M12 19h8"/>', 'db': '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
      'nuvem': '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>'}
CATS = [('back', 'Back-end'), ('front', 'Front-end'), ('dados', 'Bancos de dados'), ('nuvem', 'Nuvem e DevOps'), ('legado', 'Legado')]
TEC = [('java', 'Java', 'back', 'sistemas corporativos'), ('dotnet', '.NET Core', 'back', 'APIs e serviços'), ('python', 'Python', 'back', 'APIs, dados e automação'),
       ('php', 'PHP', 'back', 'portais e sistemas web'), ('javascript', 'JavaScript', 'front', 'aplicações web'), ('angular', 'Angular', 'front', 'sistemas web'),
       ('react', 'React', 'front', 'interfaces web e mobile'), ('g:term', 'COBOL', 'legado', 'mainframe'), ('g:db', 'IBM DB2', 'legado', 'dados do mainframe'),
       ('g:db', 'SQL Server', 'dados', 'relacional'), ('oracle', 'Oracle', 'dados', 'relacional'), ('mysql', 'MySQL', 'dados', 'relacional'),
       ('postgresql', 'PostgreSQL', 'dados', 'relacional'), ('mongodb', 'MongoDB', 'dados', 'documentos'), ('aws', 'AWS', 'nuvem', 'nuvem pública'),
       ('googlecloud', 'Google Cloud', 'nuvem', 'nuvem pública'), ('g:nuvem', 'Azure', 'nuvem', 'nuvem pública'), ('docker', 'Docker', 'nuvem', 'contêineres'),
       ('kubernetes', 'Kubernetes', 'nuvem', 'orquestração')]
NCAT = dict((c, n) for c, n in CATS)
def card_t(k, n, c, d):
    lg = ('<span class="tech tg-gl">' + svg(GL[k[2:]], 'gl') + '</span>') if k.startswith('g:') else '<span class="tech t-%s">%s</span>' % (k, logo_h(k))
    return '<li class="tg-c" data-c="%s">%s<span class="tg-cat">%s</span><b>%s</b><span class="tg-d">%s</span></li>' % (c, lg, NCAT[c], n, d)
filtros = '<button class="tg-f on" type="button" data-c="*" aria-pressed="true">Todas<em>%d</em></button>' % len(TEC) + ''.join(
    '<button class="tg-f" type="button" data-c="%s" aria-pressed="false">%s<em>%d</em></button>' % (c, n, sum(1 for t in TEC if t[2] == c)) for c, n in CATS)
tecs = r"""<!-- S10b · Tecnologias (referência Sluice: conectores em grade de cards com filtros por categoria) -->
<section class="sec tg-s" id="tecnologias" aria-labelledby="tgT">
  <div class="wrap">
    """ + cab('tgT', 'Tecnologias', 'Do COBOL ao React.', 'Uma equipe só.', 'Do COBOL que precisa continuar rodando ao aplicativo que ainda vai ser construído.') + r"""
    <div class="tg-fs rv" role="group" aria-label="Filtrar tecnologias">""" + filtros + r"""</div>
    <ul class="tg-g rv">""" + ''.join(card_t(*t) for t in TEC) + r"""<li class="tg-c tg-mais" data-c="*"><span class="tech tg-gl">+</span><span class="tg-cat">Sua stack</span><b>Não achou a sua?</b><a class="link" href="mailto:comercial@rumosolucoes.com?subject=Tecnologia%20do%20meu%20projeto">Fale com um especialista """ + SETA + r"""</a></li></ul>
  </div>
</section>

"""

# ------------------------------------------------------------------ 08 · por que a Rumo (no lugar do depoimento): frase grande e três credenciais
porque = r"""<!-- S10 · Diferenciais (referência Sluice: história de cliente, frase grande à esquerda e três números à direita); sem depoimento autorizado, entram a frase de posicionamento e as credenciais -->
<section class="sec pq-s" id="por-que" aria-labelledby="pqT">
  <div class="wrap pq-g">
    <div class="pq-tx rv">""" + ml('Por que a Rumo') + r"""<h2 class="pq-f" id="pqT">Temos a experiência, os especialistas e a estrutura técnica para desenvolver e sustentar <span class="ac">as soluções que movimentam o seu negócio.</span></h2><p class="pq-as"><span class="pq-lg" aria-hidden="true">R</span><span><b>Rumo Soluções</b>Tecnologia para sistemas de missão crítica</span></p></div>
    <ul class="pq-cr rv"><li><b>ISO 9001:2015</b><span>gestão da qualidade certificada</span></li><li><b>GPTW</b><span>entre as melhores para trabalhar em Minas Gerais e no Brasil</span></li><li><b>LGPD</b><span>processos e arquiteturas em conformidade</span></li></ul>
  </div>
</section>

"""

# ------------------------------------------------------------------ 09 · modelos de contratação (no lugar dos preços)
PLANOS = [('Escopo fechado', 'Para projetos com entregáveis definidos.', ['Entregáveis predefinidos', 'Diagnóstico gratuito antes da proposta', 'Escopo acertado no início']),
          ('Time &amp; Materials', 'Para projetos que evoluem durante o caminho.', ['Contratação sob demanda', 'Esforço ajustado à necessidade', 'Prioridades revistas a cada ciclo']),
          ('Squad dedicada', 'Para projetos de ponta a ponta.', ['Equipe multidisciplinar completa', 'SM, PO, devs, QA e DevOps', 'Integração e entrega contínuas'])]
planos = r"""<!-- S10 · Modelos de contratação (referência Sluice: três planos lado a lado), sem preços -->
<section class="sec pl-s" id="contratacao" aria-labelledby="plT">
  <div class="wrap">
    """ + cab('plT', 'Contratação', 'Três formas de contratar.', 'Um padrão de entrega.', 'Escolha o modelo que combina com o seu projeto. Em todos, o time trabalha remoto, híbrido ou presencial.') + r"""
    <div class="pl-g">""" + ''.join('<article class="pl lg-c rv"><h3>%s</h3><p>%s</p><a class="btn btn-secondary sm" href="#contato">Solicitar proposta</a><ul>%s</ul></article>' % (t, d, ''.join('<li>%s%s</li>' % (CHK, x) for x in xs)) for t, d, xs in PLANOS) + r"""</div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 10 · perguntas frequentes (padrão S13 do site, saída A)
PERG = [('Para quais setores vocês desenvolvem?', 'A Rumo opera sistemas de missão crítica nos setores financeiro, segurador, industrial e de saúde digital.'),
        ('Vocês trabalham com sistemas de missão crítica?', 'Sim. Desde 2002, a Rumo atua em sistemas de missão crítica para bancos, fintechs e seguradoras.'),
        ('A Rumo tem produtos próprios?', 'Sim. Entre eles, o PriceFleet, de precificação para locadoras de veículos, o SGAE, de gestão de água e esgoto, e o Genial, de controle de ponto digital.')]
faq = (r"""<!-- S13 · Perguntas frequentes (padrão do site) -->
<section class="sec" id="faq" aria-labelledby="fqT">
  <div class="wrap">
    <div class="cab-e rv"><h2 class="h2" id="fqT">Perguntas frequentes</h2><p>Não achou a sua? Escreva para o time e um especialista responde.</p><a class="link" href="mailto:comercial@rumosolucoes.com">comercial@rumosolucoes.com """ + SETA + r"""</a></div>
    <div class="faq rv">""" + ''.join('<div class="qa"><h3><button class="qa-q" type="button" aria-expanded="false" aria-controls="fa%d">%s%s</button></h3><div class="qa-a" id="fa%d" role="region"><div><p>%s</p></div></div></div>' % (k, q, PM, k, r) for k, (q, r) in enumerate(PERG)) + r"""</div>
  </div>
</section>

""")

# ------------------------------------------------------------------ 11 · chamada final: título central, botões e a faixa de pixels embaixo
cta = r"""<!-- S14 · CTA final (referência Sluice: título central, dois botões e a faixa de pixels em gravata embaixo) -->
<section class="ct-s" id="contato" aria-labelledby="ctT">
  <div class="wrap ct-in">
    <h2 class="ct-h rv" id="ctT">Pronto para tirar o seu projeto <span class="ac">do papel?</span></h2>
    <div class="ct-acts rv"><a class="btn btn-primary btn-luz lg" href="mailto:comercial@rumosolucoes.com?subject=Proposta%20de%20software%20ou%20aplicativo">Solicitar proposta """ + SETA + r"""</a><a class="btn btn-secondary lg" href="mailto:comercial@rumosolucoes.com?subject=Softwares%20e%20aplicativos">Fale com um especialista</a></div>
  </div>
  <canvas class="px-gr" id="pxCta" aria-hidden="true"></canvas>
</section>

"""

i = T.index('<main id="top">') + len('<main id="top">'); j = T.index('</main>')
T = T[:i] + '\n\n' + hero + fluxo + legado + bento + contador + dev + tecs + porque + planos + faq + cta + T[j:]

# ------------------------------------------------------------------ CSS
cores_logo = '\n'.join(sorted(set(re.findall(r'\.tech\.t-[a-z0-9]+ svg\{color:var\(--logo-[a-z0-9]+\)\}', HOME))))
css = r"""
/* ---------- Softwares e Aplicativos (2026-11-29): blocagem do getsluice.framer.website no preto da Rumo, acento ciano ---------- */
.ac{color:var(--brand-text)}
.ml{display:inline-flex;align-items:center;gap:10px;font-family:var(--font-mono);font-size:var(--text-small);color:var(--fg-muted)}
.ml-i{width:13px;height:13px;flex:none;transition:transform var(--dur-slow) var(--ease-out)}
.ml-i .a{fill:var(--brand)}.ml-i .b{fill:var(--brand);opacity:.3}
.ml.in .ml-i,.in > .ml .ml-i,.in .ml .ml-i{transform:rotate(90deg)}
.ml:hover .ml-i{transform:rotate(180deg)}
.lg-c{position:relative;border-radius:var(--radius-panel);background:linear-gradient(160deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgba(255,255,255,.07)}
.sk{display:block;height:8px;border-radius:var(--radius-pill);background:rgba(255,255,255,.08)}
.sk.w5{width:50%}.sk.w6{width:60%}.sk.w8{width:80%}
.sh{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:last baseline;margin-bottom:64px}
.sh-t{grid-column:1/9;display:flex;flex-direction:column;align-items:flex-start;gap:20px}
.sh-t .h2{margin:0}
.sh-t .h2 .ac{display:block}
.sh-p{grid-column:9/13;margin:0;color:var(--fg-muted);font-size:var(--text-body);line-height:var(--text-body--line-height)}
.px-gr{display:block;width:100%;height:440px}

/* 01 · hero */
.sh-hero{position:relative;background:var(--bg);padding:88px 0 0;overflow:hidden}
.sh-hero .px-gr{height:min(46vh,440px)}
.sh-hero .wrap > .ml{margin-top:12px}
.hx-bl{width:fit-content;max-width:100%}
.hx-h{margin:10px 0 0;font-size:var(--text-hero-wide);line-height:var(--text-hero-wide--line-height);letter-spacing:var(--text-hero-wide--letter-spacing);font-weight:var(--text-hero-wide--font-weight);color:var(--fg)}
.hx-h span{display:block;white-space:nowrap}
.hx-h em{font-style:normal}
.hx-pe{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:end;margin-top:56px;width:0;min-width:100%}
.hx-acts{grid-column:1/7;display:flex;flex-wrap:wrap;gap:12px}
.hx-p{grid-column:8/13;margin:0;font-size:var(--text-body);line-height:var(--text-body--line-height);color:var(--fg-muted)}
.hx-cli{margin-top:88px;border-block:1px solid var(--border)}
.hx-cli-in{display:flex;align-items:center;gap:40px}
.cli-lb{flex:none;white-space:nowrap;font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg-muted)}
.mq{flex:1;min-width:0;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent);mask-image:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent)}
.mq-t{display:flex;width:max-content;margin:0;padding:0;list-style:none;animation:mq calc(var(--dur-cinematic) * 28) linear infinite}
.mq:hover .mq-t{animation-play-state:paused}
.mq-t li{display:grid;place-items:center;width:240px;height:104px;flex:none}
.mq-t img{width:auto;height:36px;filter:brightness(0) invert(1);opacity:.5;transition:opacity var(--dur-fast)}
.mq-t li:hover img{opacity:.95}
@keyframes mq{to{transform:translateX(-50%)}}

/* 02 · como funciona */
.pp-cab{display:grid;grid-template-columns:1fr 1.4fr 1fr;padding-bottom:20px;margin-bottom:8px;border-bottom:1px solid var(--border)}
.pp-cab span{display:flex;align-items:baseline;gap:10px;font-size:var(--text-button);font-weight:600;color:var(--fg)}
.pp-cab span:nth-child(2){justify-content:center}.pp-cab span:nth-child(3){justify-content:flex-end}
.pp-cab em{font-family:var(--font-mono);font-size:var(--text-caption);font-style:normal;color:var(--brand-text)}
.pp-area{position:relative;display:grid;grid-template-columns:1fr 1.4fr 1fr;height:520px}
.pp-cv{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.pp-src,.pp-dst{position:relative;z-index:1;display:flex;flex-direction:column;justify-content:space-around;align-items:flex-start;margin:0;padding:24px 0;list-style:none}
.pp-dst{align-items:flex-end;text-align:right}
.pp-src li,.pp-dst li{display:flex;flex-direction:column;gap:2px;padding:6px 10px;border-radius:var(--radius-sm);background:var(--bg)}
.pp-src b,.pp-dst b{font-family:var(--font-mono);font-size:var(--text-small);font-weight:500;color:var(--fg)}
.pp-src span,.pp-dst span{font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg-subtle)}
.pp-mid{position:relative;z-index:1}
.pp-band{position:absolute;left:0;right:0;top:calc(50% - 40px);height:80px;box-shadow:inset 1px 0 0 rgba(127,216,245,.35),inset -1px 0 0 rgba(127,216,245,.35)}
.pp-an{position:absolute;display:flex;flex-direction:column;gap:2px;padding:8px 12px;border-radius:var(--radius-md);background:var(--color-ink-900);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12);font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg-muted);white-space:nowrap}
.pp-an b{font-weight:500;color:var(--fg)}
.pp-an.a1{left:12%;top:16%}.pp-an.a2{right:8%;top:22%}.pp-an.a3{left:36%;bottom:12%}
.pp-an::after{content:"";position:absolute;left:24px;width:1px;height:28px;background:rgba(127,216,245,.35)}
.pp-an.a1::after,.pp-an.a2::after{top:100%}.pp-an.a3::after{bottom:100%}
.pp-rod{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid var(--border);padding-top:24px;margin-top:8px}
.pp-rod div{display:flex;align-items:baseline;gap:12px}
.pp-rod div:nth-child(2){justify-content:center}.pp-rod div:nth-child(3){justify-content:flex-end}
.pp-rod b{font-size:var(--text-button);font-weight:600;color:var(--fg)}
.pp-rod span{font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg-subtle)}

/* 03 · legado */
.lm-st{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--gutter);margin:0 0 40px;padding:0;list-style:none}
.lm-st li{display:flex;gap:16px;align-items:flex-start}
.lm-n{display:grid;place-items:center;width:32px;height:32px;flex:none;border-radius:50%;box-shadow:inset 0 0 0 1px rgba(127,216,245,.45);font-family:var(--font-mono);font-size:var(--text-small);color:var(--brand-text)}
.lm-st b{display:block;margin-bottom:6px;font-size:var(--text-button);font-weight:600;color:var(--fg)}
.lm-st p{margin:0;font-size:var(--text-small);color:var(--fg-muted);max-width:340px}
.lm-pista{position:relative;border-block:1px solid var(--border)}
.lm-svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}
.lm-svg path{fill:none;stroke:var(--brand);stroke-width:1.5;stroke-dasharray:1;stroke-dashoffset:1}
.lm-svg path.vai{stroke-dashoffset:0;transition:stroke-dashoffset calc(var(--dur-cinematic) * 1.2) var(--ease-out)}
.lm-row{display:grid;grid-template-columns:180px minmax(0,1fr);align-items:center;min-height:120px}
.lm-row + .lm-row{border-top:1px dashed var(--border-strong)}
.lm-lb{display:flex;flex-direction:column;gap:4px;font-size:var(--text-button);font-weight:600;color:var(--fg)}
.lm-lb em{font-family:var(--font-mono);font-size:var(--text-caption);font-style:normal;font-weight:400;color:var(--fg-subtle)}
.lm-cel{position:relative;display:flex;align-items:center;gap:12px}
.lm-ch{position:relative;z-index:1;display:inline-flex;flex-direction:column;gap:2px;padding:8px 14px;border-radius:var(--radius-md);background:var(--color-ink-900);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12);font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg);transition:opacity var(--dur-slow) var(--ease-out),box-shadow var(--dur-base),transform var(--dur-slow) var(--ease-out)}
.lm-ch em{font-style:normal;color:var(--fg-subtle)}
.lm-ch.ativo{box-shadow:inset 0 0 0 1px var(--brand),0 0 0 4px rgba(0,172,229,.12)}
.lm-ch.foi{opacity:.3}
.lm-nv{justify-content:flex-end}
.lm-ch.nv{opacity:0;transform:translateY(8px)}
.lm-ch.nv em{color:var(--color-neon-green)}
.lm-ch.nv.on{opacity:1;transform:none;box-shadow:inset 0 0 0 1px rgba(61,220,151,.45)}
.lm-box{position:relative;z-index:1;margin-left:34%;padding:12px 18px;border-radius:var(--radius-md);background:var(--color-ink-900);box-shadow:inset 0 0 0 1px rgba(127,216,245,.3);font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg)}
.lm-rod{display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;margin-top:28px}
.lm-ct{margin:0;font-size:var(--text-h3);font-weight:500;color:var(--fg-muted)}
.lm-ct b{font-weight:600;color:var(--brand-text);font-variant-numeric:tabular-nums}
.lm-ct i{font-style:normal;color:var(--fg-subtle);margin:0 8px}
.lm-bts{display:flex;gap:12px}
.lm-dica{margin:14px 0 0;font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg-subtle)}

/* 04 · bento */
.bc-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:var(--gutter)}
.bc{grid-column:span 7;display:flex;flex-direction:column;min-height:460px;overflow:hidden}
.bc.n{grid-column:span 5}
.bc-tx{display:flex;flex-direction:column;gap:8px;padding:32px 32px 0}
.bc-tx h3,.pl h3{margin:0;font-size:var(--text-h4);line-height:var(--text-h4--line-height);letter-spacing:var(--text-h4--letter-spacing);font-weight:600;color:var(--fg)}
.bc-tx p,.pl > p{margin:0;max-width:460px;font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--fg-muted)}
.bc-il{position:relative;flex:1;min-height:280px;margin-top:24px}
.il-app{display:flex;justify-content:center;align-items:flex-end;gap:32px;overflow:hidden}
.bc-cel{position:relative;width:150px;height:250px;margin-bottom:-40px;padding:8px;border-radius:calc(var(--radius-panel) * 1.2);background:var(--color-ink-800);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14)}
.bc-cel:first-child{transform:translateY(-16px)}
.bc-ct{height:100%;display:flex;flex-direction:column;gap:10px;padding:26px 12px;border-radius:var(--radius-panel);background:var(--color-ink-950)}
.bc-so{position:absolute;left:50%;top:-30px;transform:translateX(-50%);font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg-muted)}
.bc-hero{height:64px;border-radius:var(--radius-md);background:radial-gradient(100% 100% at 100% 100%,rgba(0,172,229,.5),rgba(0,172,229,0) 70%),var(--color-ink-850)}
.bc-cg{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.bc-cg span{height:44px;border-radius:var(--radius-md);background:rgba(255,255,255,.05)}
.il-web{padding:0 32px 32px}
.bc-tb{border-radius:var(--radius-lg);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);overflow:hidden;font-family:var(--font-mono);font-size:var(--text-caption)}
.bc-tt{display:flex;justify-content:space-between;padding:10px 14px;color:var(--fg);box-shadow:inset 0 -1px 0 var(--border)}
.bc-tt em{font-style:normal;color:var(--fg-subtle)}
.bc-tr{display:grid;grid-template-columns:18px 1fr auto;gap:8px;padding:8px 14px;color:var(--fg);box-shadow:inset 0 -1px 0 var(--border)}
.bc-tr i{font-style:normal;color:var(--color-neon-green)}
.bc-tr em{font-style:normal;color:var(--fg-subtle)}
.bc-tr.nv{background:rgba(61,220,151,.08)}
.bc-tn{display:flex;align-items:center;gap:8px;padding:10px 14px;color:var(--fg-muted)}
.bc-tn i{width:6px;height:6px;border-radius:50%;background:var(--color-neon-green)}
.il-int{margin:24px 32px 36px}
.bc-hub{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.bc-hub .fio{fill:none;stroke:rgba(127,216,245,.45);stroke-width:1.5;stroke-dasharray:1;stroke-dashoffset:1;vector-effect:non-scaling-stroke;transition:stroke-dashoffset var(--dur-cinematic) var(--ease-out) var(--dur-base)}
.bc.in .bc-hub .fio{stroke-dashoffset:0}
.bc-no{position:absolute;transform:translate(-50%,-50%);padding:8px 14px;border-radius:var(--radius-pill);background:var(--color-ink-850);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12);font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg);white-space:nowrap}
.bc-no.c{left:50%;top:46%;display:grid;place-items:center;width:56px;height:56px;padding:0;border-radius:50%;background:var(--brand);color:var(--on-brand);box-shadow:0 0 0 8px rgba(0,172,229,.12),0 0 40px -6px rgba(0,172,229,.7)}
.bc-no.c .ico{width:22px;height:22px}
.il-sus{padding:0 32px 32px}
.bc-ch{border-radius:var(--radius-lg);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);overflow:hidden}
.bc-cht{display:flex;justify-content:space-between;padding:10px 16px;font-size:var(--text-caption);color:var(--fg-subtle);box-shadow:inset 0 -1px 0 var(--border)}
.bc-cht b{font-weight:600;color:var(--fg)}
.bc-msg{display:flex;gap:12px;padding:14px 16px;font-size:var(--text-small);color:var(--fg)}
.bc-msg + .bc-msg{box-shadow:inset 0 1px 0 var(--border)}
.bc-msg p{margin:0 0 6px}
.bc-av{display:grid;place-items:center;width:30px;height:30px;flex:none;border-radius:var(--radius-sm);background:var(--brand);color:var(--on-brand);font-size:var(--text-caption);font-weight:600}
.bc-q{display:flex;gap:10px;align-items:baseline}
.bc-q b{font-weight:600}.bc-q em{font-style:normal;font-size:var(--text-caption);color:var(--fg-subtle)}
.bc-df{margin:0 0 8px;padding:8px 10px;border-radius:var(--radius-sm);background:var(--color-ink-900);font-family:var(--font-mono);font-size:var(--text-caption);line-height:1.6}
.bc-df i{font-style:normal}.bc-df .m{color:var(--color-error-400)}.bc-df .p{color:var(--color-neon-green)}
.bc-bt span{display:inline-block;padding:4px 12px;border-radius:var(--radius-sm);box-shadow:inset 0 0 0 1px var(--border-strong);font-size:var(--text-caption);color:var(--fg)}

/* 05 · contador em pixels */
.pc-s{text-align:center}
.pc-lb{display:inline-flex;align-items:center;gap:10px;margin:0 0 28px;font-family:var(--font-mono);font-size:var(--text-small);color:var(--fg-muted)}
.pc-dot{width:7px;height:7px;border-radius:50%;background:var(--brand);box-shadow:0 0 0 4px rgba(0,172,229,.15)}
.pc{position:relative}
.pc-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.pc-cv{display:block;width:100%;height:150px}
.pc-ind{display:flex;justify-content:center;gap:56px;flex-wrap:wrap;margin:36px 0 0;padding:0;list-style:none;font-family:var(--font-mono);font-size:var(--text-small)}
.pc-ind li{display:flex;gap:10px;align-items:baseline}
.pc-ind span{color:var(--fg-subtle)}
.pc-ind b{font-weight:500;color:var(--brand-text)}

/* 06 · desenvolvimento */
.dv-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:center}
.dv-tx{grid-column:1/6;display:flex;flex-direction:column;align-items:flex-start;gap:24px}
.dv-tx .h2{margin:20px 0 0}
.dv-tx > p{margin:0;color:var(--fg-muted);max-width:480px}
.dv-abs{display:flex;flex-wrap:wrap;gap:8px}
.dv-ab{height:34px;padding:0 14px;border:0;border-radius:var(--radius-pill);background:none;box-shadow:inset 0 0 0 1px var(--border-strong);font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg-muted);cursor:pointer;transition:background-color var(--dur-fast),color var(--dur-fast)}
.dv-ab:hover{color:var(--fg)}
.dv-ab[aria-selected="true"]{background:var(--brand);color:var(--on-brand);box-shadow:none}
.dv-vis{grid-column:7/13;position:relative;height:460px}
.dv-ed,.dv-tm{position:absolute;border-radius:var(--radius-lg);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1),0 40px 80px -30px rgba(5,5,5,.95);overflow:hidden}
.dv-ed{left:0;top:0;width:82%;height:340px}
.dv-tm{right:0;bottom:0;width:62%;height:210px;background:var(--color-ink-900)}
.dv-bar{display:flex;align-items:center;gap:6px;height:36px;padding:0 14px;box-shadow:inset 0 -1px 0 var(--border)}
.dv-bar i{width:8px;height:8px;border-radius:50%;background:rgba(255,255,255,.14)}
.dv-bar span{margin-left:10px;font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg-subtle)}
.dv-pre,.dv-tl{margin:0;padding:18px 20px;font-family:var(--font-mono);font-size:var(--text-caption);line-height:1.75;color:var(--fg);white-space:pre;overflow:hidden}
.dv-pre i{display:inline;font-style:normal}
.dv-pre .tk-k{color:var(--brand-text)}.dv-pre .tk-s{color:var(--color-neon-green)}.dv-pre .tk-a{color:var(--color-neon-violet)}
.dv-tl{color:var(--fg-muted)}

/* 07 · tecnologias */
.tg-fs{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:24px}
.tg-f{display:inline-flex;align-items:center;gap:8px;height:36px;padding:0 14px;border:0;border-radius:var(--radius-md);background:none;box-shadow:inset 0 0 0 1px var(--border);font-size:var(--text-small);color:var(--fg-muted);cursor:pointer;transition:background-color var(--dur-fast),color var(--dur-fast)}
.tg-f em{font-family:var(--font-mono);font-size:var(--text-caption);font-style:normal;color:var(--fg-subtle)}
.tg-f:hover{color:var(--fg)}
.tg-f.on{background:rgba(255,255,255,.06);color:var(--fg);box-shadow:inset 0 0 0 1px var(--border-strong)}
.tg-f.on em{color:var(--brand-text)}
.tg-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:0;padding:0;list-style:none}
.tg-c{display:flex;flex-direction:column;align-items:flex-start;gap:4px;min-height:168px;padding:20px;border-radius:var(--radius-lg);background:linear-gradient(160deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgba(255,255,255,.07);transition:box-shadow var(--dur-fast),transform var(--dur-base) var(--ease-out)}
.tg-c:hover{transform:translateY(-3px);box-shadow:inset 0 0 0 1px rgba(127,216,245,.25)}
.tg-c[hidden]{display:none}
.tg-c .tech{display:grid;place-items:center;width:40px;height:40px;padding:0;margin-bottom:auto;gap:0;border-radius:var(--radius-md);background:var(--color-ink-850);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);font-size:var(--text-h4);color:var(--fg-muted)}
.tg-c .tech svg{width:22px;height:22px}
.tg-gl .gl{fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.tg-cat{margin-top:24px;font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg-subtle)}
.tg-c b{font-size:var(--text-button);font-weight:600;color:var(--fg)}
.tg-d{font-size:var(--text-caption);color:var(--fg-muted)}
.tg-mais{box-shadow:inset 0 0 0 1px rgba(127,216,245,.25)}
.tg-mais .tech{color:var(--brand)}
.tg-mais .link{font-size:var(--text-caption)}

/* 08 · por que a Rumo */
.pq-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:start}
.pq-tx{grid-column:1/9;display:flex;flex-direction:column;align-items:flex-start;gap:28px}
.pq-f{margin:0;font-size:var(--text-h3);line-height:1.3;letter-spacing:var(--text-h3--letter-spacing);font-weight:500;color:var(--fg);text-wrap:pretty}
.pq-as{display:flex;align-items:center;gap:14px;margin:0;font-size:var(--text-small);color:var(--fg-muted)}
.pq-as b{display:block;font-weight:600;color:var(--fg)}
.pq-lg{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--brand);color:var(--on-brand);font-weight:600}
.pq-cr{grid-column:10/13;display:flex;flex-direction:column;margin:0;padding:0;list-style:none}
.pq-cr li{display:flex;flex-direction:column;gap:6px;padding:24px 0;border-top:1px solid var(--border)}
.pq-cr li:first-child{border-top:0;padding-top:0}
.pq-cr b{font-size:var(--text-h3);font-weight:600;color:var(--fg)}
.pq-cr span{font-family:var(--font-mono);font-size:var(--text-caption);color:var(--fg-subtle)}

/* 09 · contratação */
.pl-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--gutter)}
.pl{display:flex;flex-direction:column;align-items:flex-start;gap:12px;padding:32px}
.pl .btn{margin:12px 0 8px;width:100%}
.pl ul{display:flex;flex-direction:column;gap:12px;width:100%;margin:0;padding:20px 0 0;list-style:none;border-top:1px solid var(--border)}
.pl li{display:flex;gap:10px;align-items:center;font-size:var(--text-small);color:var(--fg)}
.pl li .ico{color:var(--brand)}

/* 11 · chamada final */
.ct-s{position:relative;background:var(--bg);padding:var(--section-y) 0 0;overflow:hidden}
.ct-in{display:flex;flex-direction:column;align-items:center;gap:32px;text-align:center}
.ct-h{margin:0;max-width:980px;font-size:var(--text-h1);line-height:var(--text-h1--line-height);letter-spacing:var(--text-h1--letter-spacing);font-weight:600;color:var(--fg);text-wrap:balance}
.ct-acts{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
.ct-s .px-gr{margin-top:56px;height:360px}

/* responsivo */
@media (max-width:1180px){
  .tg-g{grid-template-columns:repeat(3,minmax(0,1fr))}
  .dv-tx{grid-column:1/-1;margin-bottom:48px}.dv-vis{grid-column:1/-1}
}
@media (max-width:960px){
  .sh{margin-bottom:40px}.sh-t,.sh-p{grid-column:1/-1}.sh-p{margin-top:20px}
  .hx-bl{width:auto}.hx-pe{width:auto}.hx-h span{white-space:normal}
  .hx-acts,.hx-p{grid-column:1/-1}.hx-p{margin-top:24px}
  .hx-cli-in{flex-direction:column;align-items:flex-start;gap:8px;padding-top:20px}.mq{width:100%}
  .pp-cab{display:none}
  .pp-area{display:flex;flex-direction:column;gap:24px;height:auto}
  .pp-cv,.pp-band{display:none}
  .pp-src,.pp-dst{flex-direction:row;flex-wrap:wrap;gap:8px;padding:0;align-items:stretch;text-align:left}
  .pp-src li,.pp-dst li{box-shadow:inset 0 0 0 1px var(--border)}
  .pp-mid{display:flex;flex-direction:column;gap:8px}
  .pp-an{position:static}.pp-an::after{display:none}
  .pp-rod{grid-template-columns:1fr;gap:12px}.pp-rod div{justify-content:flex-start!important}
  .lm-st{grid-template-columns:1fr;gap:24px}
  .lm-row{grid-template-columns:1fr;gap:12px;padding:20px 0}
  .lm-cel{flex-wrap:wrap}.lm-nv{justify-content:flex-start}.lm-box{margin-left:0}
  .lm-svg{display:none}
  .bc,.bc.n{grid-column:1/-1}
  .dv-vis{height:420px}
  .pq-tx,.pq-cr{grid-column:1/-1}.pq-cr{margin-top:40px}.pq-cr li:first-child{border-top:1px solid var(--border);padding-top:24px}
  .pl-g{grid-template-columns:1fr}
  .tg-g{grid-template-columns:1fr 1fr}
}
@media (max-width:640px){
  .hx-h{font-size:var(--text-h2);line-height:var(--text-h2--line-height)}
  .ct-h{font-size:var(--text-h2);line-height:var(--text-h2--line-height)}
  .sh-hero .px-gr{height:240px}.ct-s .px-gr{height:220px}
  .bc-tx{padding:24px 24px 0}.il-web,.il-sus{padding:0 20px 24px}.il-app{gap:16px}
  .dv-ed{width:100%}.dv-tm{width:88%}
  .pc-cv{height:90px}.pc-ind{gap:20px}
  .tg-g{grid-template-columns:1fr}.tg-c{min-height:0}.tg-cat{margin-top:12px}
  .lm-ct{font-size:var(--text-h4)}
}
@media (prefers-reduced-motion:reduce){
  .mq-t{animation:none;flex-wrap:wrap;width:auto;justify-content:center}.mq-t li[aria-hidden]{display:none}
  .bc-hub .fio{stroke-dashoffset:0;transition:none}
  .lm-svg path.vai{transition:none}
  .ml-i{transition:none}
}
""" + cores_logo + '\n'
T = troca(T, '</style></head>', css + '</style></head>')

# ------------------------------------------------------------------ JavaScript
js = r"""/* ---------- Softwares: cores dos tokens para os canvas (sem cor escrita no código) ---------- */
const swCor = (() => { const tok = getComputedStyle(document.documentElement); return v => { let h = tok.getPropertyValue(v).trim(); if (!h.startsWith('#')) return [0, 172, 229]; if (h.length === 4) h = '#' + h[1] + h[1] + h[2] + h[2] + h[3] + h[3]; return [1, 3, 5].map(k => parseInt(h.slice(k, k + 2), 16)); }; })();
const swRgb = c => 'rgb(' + c[0] + ',' + c[1] + ',' + c[2] + ')';
const swVisivel = (el, liga, desliga) => { if (!('IntersectionObserver' in window)) { liga(); return; } new IntersectionObserver(es => es.forEach(e => e.isIntersecting ? liga() : desliga())).observe(el); };

/* ---------- Softwares: faixa de pixels em gravata (hero e chamada final). Pausa fora da tela; com movimento reduzido, um quadro parado ---------- */
function swGravata(cv){
  if (!cv) return;
  const c = cv.getContext('2d'), AZ = swRgb(swCor('--brand'));
  const cel = 5; let W = 0, H = 0, S = [], F = [], raf = 0, on = false;
  const meia = x => { const k = Math.abs(x - W / 2) / (W / 2); return H * .03 + H * .47 * Math.pow(k, 1.3); };
  /* dois grupos: os que atravessam a gravata inteira e os de borda, que só aparecem longe do centro e dão volume aos extremos */
  const novo = (borda, x0) => ({ borda, u: (Math.random() < .5 ? -1 : 1) * (borda ? Math.random() : Math.pow(Math.random(), .8)), x: x0 === undefined ? -Math.random() * W * .25 : x0, v: .5 + Math.random() * 1.7, L: 3 + Math.floor(Math.random() * (borda ? 12 : 16)), a: .18 + Math.random() * .82 });
  const peso = (s, x) => { if (!s.borda) return 1; const k = Math.abs(x - W / 2) / (W / 2); return Math.max(0, Math.min(1, (k - .22) / .45)); };
  const medir = () => { const r = cv.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0);
    S = Array.from({ length: Math.round(W / 3) }, () => novo(false, Math.random() * W)).concat(Array.from({ length: Math.round(W / 1.25) }, () => novo(true, Math.random() * W)));
    F = Array.from({ length: Math.round(W * H / 700) }, () => [Math.floor(Math.random() * W / cel) * cel, Math.floor(Math.random() * H / cel) * cel]); };
  const quadro = () => {
    c.clearRect(0, 0, W, H); c.fillStyle = AZ; c.globalAlpha = .07; F.forEach(p => c.fillRect(p[0], p[1], cel - 2, cel - 2));
    for (const s of S) {
      s.x += s.v; if (s.x - s.L * cel > W) Object.assign(s, novo(s.borda));
      for (let k = 0; k < s.L; k++) { const x = Math.floor((s.x - k * cel) / cel) * cel; if (x < 0 || x > W) continue; const al = s.a * (1 - k / s.L) * peso(s, x); if (al < .02) continue; const y = Math.round((H / 2 + s.u * meia(x)) / cel) * cel; c.globalAlpha = al; c.fillRect(x, y, cel - 1, cel - 1); }
    }
    c.globalAlpha = 1;
  };
  const passo = () => { quadro(); if (on) raf = requestAnimationFrame(passo); };
  medir(); quadro();
  addEventListener('resize', () => { medir(); quadro(); });
  if (reduce) return;
  swVisivel(cv, () => { if (!on) { on = true; raf = requestAnimationFrame(passo); } }, () => { on = false; cancelAnimationFrame(raf); });
}
swGravata($('#pxHero')); swGravata($('#pxCta'));

/* ---------- Softwares: como funciona; pixels saem das entradas, cruzam o desenvolvimento e chegam às entregas ---------- */
(function fluxoSw(){
  const area = $('#ppArea'), cv = $('#ppCv'); if (!area || !cv) return;
  const c = cv.getContext('2d'), CB = swRgb(swCor('--brand')), CL = swRgb(swCor('--color-light-core'));
  let W = 0, H = 0, src = [], dst = [], m0 = 0, m1 = 0, my = 0, P = [], raf = 0, on = false;
  const bz = (a, b, t) => { const u = 1 - t, mx = (a[0] + b[0]) / 2; return [u * u * u * a[0] + 3 * u * u * t * mx + 3 * u * t * t * mx + t * t * t * b[0], u * u * u * a[1] + 3 * u * u * t * a[1] + 3 * u * t * t * b[1] + t * t * t * b[1]]; };
  const medir = () => {
    const r = area.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0);
    const mid = $('.pp-band').getBoundingClientRect(); m0 = mid.left - r.left; m1 = mid.right - r.left; my = mid.top - r.top + mid.height / 2;
    src = $$('.pp-src li').map((li, k, a) => { const b = li.getBoundingClientRect(); return { p: [b.right - r.left + 6, b.top - r.top + b.height / 2], e: [m0, my + (k - (a.length - 1) / 2) * 7] }; });
    dst = $$('.pp-dst li').map((li, k, a) => { const b = li.getBoundingClientRect(); return { p: [b.left - r.left - 6, b.top - r.top + b.height / 2], s: [m1, my + (k - (a.length - 1) / 2) * 7] }; });
  };
  const ponto = (q, t) => { if (t < .35) return bz(src[q.a].p, src[q.a].e, t / .35); if (t < .65) { const k = (t - .35) / .3, e = src[q.a].e, s = dst[q.b].s; return [e[0] + (s[0] - e[0]) * k, e[1] + (s[1] - e[1]) * k]; } return bz(dst[q.b].s, dst[q.b].p, (t - .65) / .35); };
  const nova = () => ({ a: Math.floor(Math.random() * src.length), b: Math.floor(Math.random() * dst.length), t: 0, v: .0022 + Math.random() * .003, al: .4 + Math.random() * .6 });
  const quadro = () => {
    c.clearRect(0, 0, W, H);
    c.fillStyle = CL; c.globalAlpha = .14;
    src.forEach(s => { for (let k = 0; k <= 40; k++) { const p = bz(s.p, s.e, k / 40); c.fillRect(p[0], p[1], 2, 2); } });
    dst.forEach(s => { for (let k = 0; k <= 40; k++) { const p = bz(s.s, s.p, k / 40); c.fillRect(p[0], p[1], 2, 2); } });
    c.fillStyle = CB;
    for (let x = m0; x < m1; x += 6) for (let y = my - 36; y < my + 36; y += 6) { c.globalAlpha = Math.random() < .14 ? .5 : .07; c.fillRect(x, y, 3, 3); }
    for (const q of P) { q.t += q.v; if (q.t >= 1) Object.assign(q, nova()); for (let k = 0; k < 4; k++) { const p = ponto(q, Math.max(0, q.t - k * .006)); c.globalAlpha = q.al * (1 - k / 4); c.fillRect(Math.round(p[0] / 3) * 3, Math.round(p[1] / 3) * 3, 3, 3); } }
    c.globalAlpha = 1;
  };
  const ligar = () => { if (getComputedStyle(cv).display === 'none') return; medir(); if (!P.length) P = Array.from({ length: 70 }, () => Object.assign(nova(), { t: Math.random() })); quadro(); };
  const passo = () => { quadro(); if (on) raf = requestAnimationFrame(passo); };
  ligar(); addEventListener('resize', ligar);
  if (reduce) return;
  swVisivel(area, () => { if (!on && getComputedStyle(cv).display !== 'none') { ligar(); on = true; raf = requestAnimationFrame(passo); } }, () => { on = false; cancelAnimationFrame(raf); });
})();

/* ---------- Softwares: legado; cada clique leva um módulo do legado para a nuvem, passando pela Rumo ---------- */
(function legadoSw(){
  const P = $('#lmP'); if (!P) return;
  const leg = $$('.lm-leg .lm-ch'), nv = $$('.lm-nv .lm-ch'), box = $('#lmBox'), path = $('#lmPath'), go = $('#lmGo'), re = $('#lmRe'), A = $('#lmA'), B = $('#lmB');
  let k = 0, ocupado = false, ts = [];
  const espera = (f, ms) => ts.push(setTimeout(f, reduce ? 0 : ms));
  const linha = (a, b) => {
    if (getComputedStyle(path.parentNode).display === 'none') return;
    const r = P.getBoundingClientRect(), pa = a.getBoundingClientRect(), pb = box.getBoundingClientRect(), pc = b.getBoundingClientRect();
    const x1 = pa.left - r.left + pa.width / 2, y1 = pa.bottom - r.top, x2 = pb.left - r.left, y2 = pb.top - r.top + pb.height / 2, x3 = pb.right - r.left, x4 = pc.left - r.left + pc.width / 2, y4 = pc.top - r.top;
    path.setAttribute('d', 'M' + x1 + ' ' + y1 + ' C' + x1 + ' ' + (y2 - 10) + ' ' + (x2 - 60) + ' ' + y2 + ' ' + x2 + ' ' + y2 + ' M' + x3 + ' ' + y2 + ' C' + (x4 - 20) + ' ' + y2 + ' ' + x4 + ' ' + (y2 + 10) + ' ' + x4 + ' ' + y4);
    path.classList.remove('vai'); void path.getBoundingClientRect(); path.classList.add('vai');
  };
  const conta = () => { A.textContent = k; B.textContent = leg.length - k; go.textContent = k < leg.length ? 'Migrar o próximo módulo' : 'Todos os módulos na nuvem'; };
  const migrar = () => {
    if (ocupado || k >= leg.length) return; ocupado = true;
    const a = leg[k], b = nv[k], nome = a.firstChild.textContent;
    leg.forEach(x => x.classList.remove('ativo')); a.classList.add('ativo'); linha(a, b);
    box.textContent = 'Refatorando ' + nome;
    espera(() => { box.textContent = 'Testes ok, publicando ' + nome; }, 900);
    espera(() => { a.classList.remove('ativo'); a.classList.add('foi'); b.classList.add('on'); k++; box.textContent = nome + ' no ar, na nuvem'; conta(); ocupado = false; }, 1700);
  };
  const zerar = () => { ts.forEach(clearTimeout); ts = []; k = 0; ocupado = false; leg.forEach(x => x.classList.remove('ativo', 'foi')); nv.forEach(x => x.classList.remove('on')); path.classList.remove('vai'); path.setAttribute('d', ''); box.textContent = 'Pronto para migrar o primeiro módulo'; conta(); };
  go.addEventListener('click', migrar); re.addEventListener('click', zerar);
  if ('IntersectionObserver' in window) { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.disconnect(); espera(migrar, 500); } }), { threshold: .5 }); io.observe(P); }
})();

/* ---------- Softwares: contador desenhado em pontos (fonte 5 × 7), conta ao entrar na tela ---------- */
(function contadorSw(){
  const cv = $('#pcCv'); if (!cv) return;
  const c = cv.getContext('2d'), CB = swRgb(swCor('--brand')), CL = swRgb(swCor('--color-light-core'));
  const F = { '0': '01110100011001110101110011000101110', '1': '00100011000010000100001000010001110', '2': '01110100010000100010001000100011111', '3': '11110000010000101110000010000111110',
    '4': '00010001100101010010111110001000010', '5': '11111100001111000001000011000101110', '6': '00110010001000011110100011000101110', '7': '11111000010001000100010000100001000',
    '8': '01110100011000101110100011000101110', '9': '01110100011000101111000010001001100', '+': '00000001000010011111001000010000000', '.': '00000000000000000000000000110001100' };
  const fmt = new Intl.NumberFormat('pt-BR'); let W = 0, H = 0, v = 70000;
  const medir = () => { const r = cv.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0); };
  const desenha = n => {
    const t = '+' + fmt.format(n), cols = t.length * 6 - 1, p = Math.min(Math.floor(H / 7), Math.floor(W / 46)), x0 = Math.round((W - cols * p) / 2), y0 = Math.round((H - 7 * p) / 2), q = Math.max(2, Math.round(p * .72));
    c.clearRect(0, 0, W, H);
    [...t].forEach((ch, i) => { const g = F[ch]; if (!g) return; for (let r = 0; r < 7; r++) for (let k = 0; k < 5; k++) { const on = g[r * 5 + k] === '1'; c.fillStyle = on ? CB : CL; c.globalAlpha = on ? 1 : .03; c.fillRect(x0 + (i * 6 + k) * p, y0 + r * p, q, q); } });
    c.globalAlpha = 1;
  };
  medir(); desenha(v); addEventListener('resize', () => { medir(); desenha(v); });
  if (reduce || !('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; io.disconnect(); const t0 = performance.now(); const f = t => { const k = Math.min(1, (t - t0) / 1800), e2 = 1 - Math.pow(1 - k, 3); v = Math.round(70000 * e2); desenha(v); if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); }), { threshold: .5 });
  io.observe(cv);
})();

/* ---------- Softwares: desenvolvimento; as abas trocam o código e o terminal digita uma vez ao entrar na tela ---------- */
(function devSw(){
  const abs = $$('.dv-ab'); if (!abs.length) return;
  const pres = $$('.dv-pre'), nome = $('#dvF');
  const escolhe = k => { abs.forEach((b, i) => { b.setAttribute('aria-selected', i === k ? 'true' : 'false'); b.tabIndex = i === k ? 0 : -1; }); pres.forEach((p, i) => { p.hidden = i !== k; }); nome.textContent = pres[k].dataset.f; };
  abs.forEach((b, i) => { b.addEventListener('click', () => escolhe(i)); b.addEventListener('keydown', e => { const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (!d) return; e.preventDefault(); const n = (i + d + abs.length) % abs.length; escolhe(n); abs[n].focus(); }); });
  escolhe(0);
  const tl = $('#dvTl'); if (!tl || reduce || !('IntersectionObserver' in window)) return;
  const L = tl.dataset.l.split('|'); tl.textContent = '';
  const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; io.disconnect(); let l = 0, ch = 0, txt = '';
    const vai = () => { if (l >= L.length) return; const linha = L[l]; if (l === 0) { txt += linha[ch++] || ''; tl.textContent = txt; if (ch < linha.length) return setTimeout(vai, 45); } else { txt += linha; tl.textContent = txt; }
      l++; ch = 0; if (l < L.length) { txt += '\n'; setTimeout(vai, l === 1 ? 500 : 420); } };
    setTimeout(vai, 600); }), { threshold: .5 });
  io.observe(tl);
})();

/* ---------- Softwares: filtros das tecnologias ---------- */
(function filtroSw(){
  const fs = $$('.tg-f'); if (!fs.length) return;
  const cs = $$('.tg-c');
  fs.forEach(f => f.addEventListener('click', () => { const k = f.dataset.c; fs.forEach(x => { const on = x === f; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on ? 'true' : 'false'); }); cs.forEach(c => { c.hidden = !(k === '*' || c.dataset.c === k || c.dataset.c === '*'); }); }));
})();

"""
T = troca(T, "/* ---------- abertura: os números contam ao entrar na tela ---------- */", js + "/* ---------- abertura: os números contam ao entrar na tela ---------- */")

io.open(os.path.join(aqui, 'modelo.html'), 'w', encoding='utf-8').write(T)
print('ok', len(T))
