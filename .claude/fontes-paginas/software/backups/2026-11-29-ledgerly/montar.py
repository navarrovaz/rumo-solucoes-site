# Monta .claude/fontes-paginas/software/modelo.html: Softwares e Aplicativos na blocagem do ledgerly-template.framer.website
# (esboço aprovado pelo usuário em 2026-11-29), adaptada ao preto da Rumo. Fatos só de rumo-cowork/knowledge/rumo.md.
#   python montar.py   e depois   node gerar.mjs <raiz>
# Base: cabeça, CSS comum, menu, rodapé e JS comum vêm do modelo da página de IA.
# A versão anterior (hero com foto e blocagem SoftDesign) está em backups/2026-11-29-indicadores/.
import io, os, re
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
I = {
 'grid': '<rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/>',
 'caixa': '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5"/><path d="M12 13v8"/>',
 'pessoas': '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6"/><path d="M16 4a4 4 0 0 1 0 8"/><path d="M22 21c0-3-2-5-5-5.5"/>',
 'plug': '<path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/>',
 'graf': '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/>',
 'busca': '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
 'term': '<path d="m4 17 6-6-6-6"/><path d="M12 19h8"/>',
 'refaz': '<path d="M3 12a9 9 0 0 1 15-6.7L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-15 6.7L3 16"/><path d="M8 16H3v5"/>',
 'faisca': '<path d="M12 3v4"/><path d="M12 17v4"/><path d="M3 12h4"/><path d="M17 12h4"/><path d="m6 6 2.5 2.5"/><path d="m15.5 15.5 2.5 2.5"/><path d="m6 18 2.5-2.5"/><path d="m15.5 8.5 2.5-2.5"/>',
 'ciclo': '<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>',
 'escudo': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10"/><path d="m9 12 2 2 4-4"/>',
 'selo': '<circle cx="12" cy="8" r="6"/><path d="M15.5 13 17 22l-5-3-5 3 1.5-9"/>',
 'coracao': '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"/>',
 'cadeado': '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 'nuvem': '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>',
 'db': '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
}
ic = lambda k: svg(I[k])
ESTRELA = '<svg class="est-i" viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/></svg>'
cab = lambda iid, tit, txt, cls='': '<div class="lg-cab%s rv"><h2 class="lg-h" id="%s">%s</h2><p>%s</p></div>' % (cls, iid, tit, txt)

# ------------------------------------------------------------------ cabeça
T = troca(T, '<title>Inteligência Artificial · Rumo Soluções</title>', '<title>Softwares e Aplicativos · Rumo Soluções</title>')
T = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Sistemas sob medida, aplicativos iOS e Android, remodelagem de sistemas legados e integrações entre sistemas, do diagnóstico à sustentação.">', T, count=1)
T = re.sub(r'/\* Inteligência Artificial \(Rumo AI\):[^\n]*\*/', '/* Softwares e Aplicativos: blocagem de referência ledgerly-template.framer.website adaptada ao preto da Rumo (cards ink-925 → ink-950 sem contorno forte, luz ciano), grid de 12 colunas do .wrap (1440px), acento ciano (2.5). Valores em design-system/tokens.css · design system v0.8.8 */', T, count=1)

# ------------------------------------------------------------------ 01 · hero: texto à esquerda; painel de um sistema e um celular inclinado à direita
MENU_PN = [('grid', 'Painel', True), ('caixa', 'Pedidos', False), ('pessoas', 'Clientes', False), ('plug', 'Integrações', False), ('graf', 'Relatórios', False)]
pn_side = '<div class="pn-side"><span class="pn-marca"><i></i>Seu sistema</span>' + ''.join('<span%s>%s%s</span>' % (' class="on"' if on else '', ic(k), t) for k, t, on in MENU_PN) + '</div>'
KP = [('Pedidos no mês', '3.482', '+9% sobre outubro'), ('Entregas no prazo', '97%', 'Meta de 95%'), ('Integrações ativas', '12', 'Todas sincronizadas')]
pn_kp = '<div class="pn-k">' + ''.join('<div class="pn-kp"><span>%s</span><b>%s</b><em>%s</em></div>' % k for k in KP) + '</div>'
graf = ('<div class="pn-gr"><div class="pn-gt"><b>Pedidos por mês</b><span>Últimos 6 meses</span></div>'
        '<svg class="pn-svg" viewBox="0 0 400 130" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="pnA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="currentColor" stop-opacity=".28"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></linearGradient></defs>'
        '<path class="pn-gl" d="M0 32H400M0 72H400M0 112H400"/>'
        '<path class="pn-ar" d="M0 100 C40 96 60 84 100 86 S160 70 200 74 S260 48 300 52 S360 26 400 18 V130 H0Z" fill="url(#pnA)"/>'
        '<path class="pn-ln" pathLength="1" d="M0 100 C40 96 60 84 100 86 S160 70 200 74 S260 48 300 52 S360 26 400 18"/></svg>'
        '<div class="pn-ms"><span>Jun</span><span>Jul</span><span>Ago</span><span>Set</span><span>Out</span><span>Nov</span></div></div>')
INT = [('ERP', 'Sincronizado'), ('CRM', 'Sincronizado'), ('Pagamentos', 'Sincronizado'), ('Legado COBOL', 'Conectado')]
pn_int = '<div class="pn-in"><div class="pn-gt"><b>Integrações</b><span>4</span></div>' + ''.join('<div class="pn-it"><span>%s</span><em>%s</em></div>' % x for x in INT) + '</div>'
painel = ('<div class="pn">' + pn_side + '<div class="pn-main"><div class="pn-top"><b>Painel</b><span class="pl">Novembro</span><span class="bs">' + ic('busca') + 'Buscar pedidos</span></div>'
          + pn_kp + '<div class="pn-row">' + graf + pn_int + '</div></div></div>')
celular = ('<div class="fn"><div class="fn-tela"><div class="fn-st"><span>9:41</span><i></i></div><div class="fn-top"><b>Meus pedidos</b><span class="fn-av"></span></div>'
           '<div class="fn-card"><span class="fn-cap">Pedido 2041</span><b>Em rota de entrega</b><div class="fn-pr"><i class="ok"></i><i class="ok"></i><i class="ok"></i><i></i></div><span class="fn-cap">Previsão: hoje, até 18h</span></div>'
           + ''.join('<div class="fn-li"><span><i></i>%s</span><em>%s</em></div>' % x for x in [('Pedido 2040', 'Entregue'), ('Pedido 2038', 'Entregue'), ('Pedido 2035', 'Entregue')])
           + '<span class="fn-bt">Acompanhar pedido</span><div class="fn-tab"><i class="on"></i><i></i><i></i><i></i></div></div></div>')
hero = r"""<!-- S02 · Hero de página interna (referência Ledgerly): texto à esquerda; à direita, o painel ilustrativo de um sistema sob medida e um celular inclinado, sobre a grade de pontos -->
<section class="lh" id="hero" aria-labelledby="lhT">
  <span class="lh-dots" aria-hidden="true"></span><span class="lh-luz" aria-hidden="true"></span>
  <div class="wrap lh-g">
    <div class="lh-tx">
      <span class="lh-selo rv">Softwares e aplicativos</span>
      <h1 class="lh-h1 rv" id="lhT"><span>Projetos sob medida,</span> <span>remodelagem de legados</span> <span>e integração de serviços.</span></h1>
      <p class="lead rv">Desenvolvemos sistemas e aplicativos totalmente sob medida, modernizamos tecnologias legadas e integramos plataformas para impulsionar a eficiência e a evolução do seu negócio.</p>
      <div class="lh-acts rv"><a class="btn btn-primary btn-luz sm" href="#contato">Solicitar proposta """ + SETA + r"""</a><a class="btn btn-secondary sm" href="mailto:comercial@rumosolucoes.com?subject=Softwares%20e%20aplicativos">Fale com um especialista</a></div>
      <div class="lh-nota rv"><span class="est">""" + ESTRELA * 5 + r"""</span><span><b>5.0</b> Nota no Google</span></div>
    </div>
    <div class="lh-vis rv" role="img" aria-label="Ilustração: painel de um sistema sob medida e o aplicativo do mesmo sistema num celular">""" + painel + celular + r"""</div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 02 · faixa de logos (só os autorizados, rumo.md 16.3)
CLI9 = [('mercantil', 'Banco Mercantil'), ('santander', 'Santander'), ('bs2', 'Banco BS2'), ('ole-consignado', 'Olé Consignado'), ('mrv', 'MRV Engenharia'),
        ('hexagon', 'Hexagon'), ('grupo-barigui', 'Grupo Barigui'), ('carbel', 'Carbel'), ('augusto-cury', 'Augusto Cury')]
logos = lambda esc: ''.join('<li%s><img src="../../assets/clientes/%s.png" width="155" height="36" alt="%s" loading="lazy"></li>' % (' aria-hidden="true"' if esc else '', c, '' if esc else n) for c, n in CLI9)
clientes = r"""<!-- S08 · Clientes (referência Ledgerly: faixa de logos em movimento), só os autorizados (rumo.md 16.3) -->
<section class="lg-cli" id="clientes" aria-labelledby="clT">
  <div class="wrap">
    <p class="lg-cli-t rv" id="clT">Empresas que confiam na Rumo</p>
    <div class="mq rv"><ul class="mq-t">""" + logos(False) + logos(True) + r"""</ul></div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 03 · o que desenvolvemos: bento 7 + 5 / 5 + 7 com mini interfaces
mini_cel = lambda so, cls: ('<div class="lb-cel %s"><span class="lb-so">%s</span><div class="lb-ct"><span class="sk w6"></span><span class="lb-hero"></span><span class="sk w8"></span><span class="sk w5"></span>'
                            '<div class="lb-cg"><span></span><span></span></div></div></div>' % (cls, so))
il_app = '<div class="lb-il il-app">' + mini_cel('iOS', 'c1') + '<span class="lb-chip">Nativo ou híbrido</span>' + mini_cel('Android', 'c2') + '</div>'
il_web = ('<div class="lb-il il-web"><div class="lb-nav"><div class="lb-bar"><i></i><i></i><i></i><span>portal.suaempresa.com.br</span></div>'
          '<div class="lb-wc"><span class="sk w5"></span><div class="lb-wk"><span></span><span></span><span></span></div><div class="lb-wb">' + ''.join('<i style="height:%d%%"></i>' % h for h in (38, 54, 46, 70, 62, 84, 76)) + '</div></div></div></div>')
NOS = [('ERP', 14, 22), ('CRM', 86, 22), ('APIs', 10, 74), ('Legado', 90, 74), ('Nuvem', 50, 92)]
il_int = ('<div class="lb-il il-int"><svg class="lb-hub" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">' + ''.join('<path class="fio" pathLength="1" d="M50 48 L%d %d"/>' % (x, y) for _, x, y in NOS) + '</svg>'
          + '<span class="lb-no c">' + ic('ciclo') + '</span>' + ''.join('<span class="lb-no" style="left:%d%%;top:%d%%">%s</span>' % (x, y, n) for n, x, y in NOS) + '</div>')
PAP = [('SM', 'Scrum master'), ('PO', 'Product owner'), ('FE', 'Front-end'), ('BE', 'Back-end'), ('QA', 'Qualidade'), ('DO', 'DevOps')]
COLS = [('A fazer', ['Tela de login', 'API de pedidos']), ('Em andamento', ['Integração com o ERP']), ('Entregue', ['Cadastro de clientes', 'Relatório mensal'])]
il_sq = ('<div class="lb-il il-sq"><div class="lb-pap">' + ''.join('<span title="%s">%s</span>' % (t, s) for s, t in PAP) + '</div><div class="lb-kb">'
         + ''.join('<div class="lb-col"><b>%s</b>%s</div>' % (c, ''.join('<span>%s</span>' % x for x in xs)) for c, xs in COLS) + '</div></div>')
BENTO = [('', 'Aplicativos iOS e Android', 'Nativos ou híbridos, projetados para performance, segurança e uma boa experiência de uso.', il_app),
         (' n', 'Sistemas web e portais', 'Portais corporativos e sistemas que funcionam em qualquer navegador.', il_web),
         (' n', 'Integrações e APIs', 'Integrações complexas entre sistemas, microsserviços e APIs.', il_int),
         ('', 'Squads ágeis dedicadas', 'Equipes completas, com SM, PO, devs front e back, QA e DevOps, do início ao fim do projeto.', il_sq)]
bento = r"""<!-- S04 · Serviços (referência Ledgerly: bento 7 + 5 / 5 + 7, cada card com uma mini interface) -->
<section class="sec lb-s" id="servicos" aria-labelledby="lbT">
  <div class="wrap">
    """ + cab('lbT', 'Do aplicativo ao sistema crítico', 'Experiência, especialistas e estrutura técnica para desenvolver e sustentar as soluções que movimentam o seu negócio.') + r"""
    <div class="lb-g">""" + ''.join('<article class="lb lg-c%s rv"><div class="lb-tx"><h3>%s</h3><p>%s</p></div>%s</article>' % b for b in BENTO) + r"""</div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 04 · legado: pasta com os arquivos à esquerda, três itens à direita
pasta = ('<div class="ll-il lg-c rv" aria-hidden="true"><div class="ll-pasta">'
         '<div class="ll-f f1"><span class="ll-tg">COBOL</span><b>PEDIDOS.cbl</b><pre>PROCEDURE DIVISION.\n  PERFORM CALCULA-TOTAL.\n  MOVE WS-TOTAL TO SAIDA.</pre></div>'
         '<div class="ll-f f2"><span class="ll-tg">DB2</span><b>CLIENTES</b><div class="ll-tb"><i></i><i></i><i></i><i></i></div></div>'
         '<div class="ll-f f3"><span class="ll-tg nv">Nuvem</span><b>api/pedidos</b><pre>GET  /pedidos\nPOST /pedidos\n200  OK</pre></div>'
         '<div class="ll-frente"><div><b>Sistema legado</b><span>Em modernização</span></div><span class="ll-seta">' + SETA + '</span></div></div></div>')
LL = [('term', 'Do COBOL à nuvem', 'Do COBOL e do DB2 à nuvem nativa e aos microsserviços.'),
      ('refaz', 'Refatoração do que já existe', 'Código antigo reorganizado e atualizado, sem perder as regras do negócio.'),
      ('faisca', 'IA no sistema legado', 'A IA se conecta ao legado sem reestruturar a infraestrutura nem parar a operação.')]
legado = r"""<!-- S10 · Diferenciais (referência Ledgerly: ilustração à esquerda, título e três itens com ícone à direita): do legado ao moderno -->
<section class="sec ll-s" id="legado" aria-labelledby="llT">
  <div class="wrap ll-g">
    """ + pasta + r"""
    <div class="ll-tx">
      <div class="rv"><h2 class="lg-h" id="llT">Seu legado, modernizado</h2><p>Modernizamos e refatoramos sistemas legados, da linguagem de mainframe à nuvem nativa.</p></div>
      <a class="btn btn-secondary sm rv" href="mailto:comercial@rumosolucoes.com?subject=Moderniza%C3%A7%C3%A3o%20de%20sistema%20legado">Falar sobre o meu legado</a>
      <ul class="ll-li">""" + ''.join('<li class="rv"><span class="ll-ic">%s</span><div><b>%s</b><span>%s</span></div></li>' % (ic(k), t, d) for k, t, d in LL) + r"""</ul>
    </div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 05 · em 3 etapas, ligadas por uma linha tracejada
ETAPAS = [('busca', 'Diagnóstico gratuito', 'Avaliação sem custo dos gargalos de arquitetura, dos riscos e do tamanho ideal do time.'),
          ('ciclo', 'Desenvolvimento em ciclos', 'Desenvolvimento iterativo, com integração e entrega contínuas.'),
          ('escudo', 'Sustentação', 'Suporte especializado 24/7, com monitoramento preventivo e SLAs rígidos.')]
etapas = r"""<!-- S05 · Narrativa (referência Ledgerly: três etapas ligadas por uma linha tracejada, que acendem em sequência ao entrar na tela) -->
<section class="sec le-s" id="como-funciona" aria-labelledby="leT">
  <div class="wrap">
    """ + cab('leT', 'Do diagnóstico à entrega, em 3 etapas', 'Um caminho claro para cada projeto, do primeiro contato à operação no ar.') + r"""
    <ol class="le-g">""" + ''.join('<li class="le"><span class="le-ic"><em>%02d</em>%s</span><h3>%s</h3><p>%s</p></li>' % (n + 1, ic(k), t, d) for n, (k, t, d) in enumerate(ETAPAS)) + r"""</ol>
  </div>
</section>

"""

# ------------------------------------------------------------------ 06 · como contratar: texto à esquerda, 2 × 2 cards à direita
il_esc = '<div class="lc-il"><div class="lc-ck">' + ''.join('<span><i>%s</i><em class="sk w%d"></em></span>' % (CHK, w) for w in (8, 6, 7)) + '</div></div>'
il_tm = '<div class="lc-il"><div class="lc-hr">' + ''.join('<i style="height:%d%%"></i>' % h for h in (40, 64, 52, 80, 58)) + '</div></div>'
il_fmt = '<div class="lc-il"><div class="lc-seg"><span>Remoto</span><span class="on">Híbrido</span><span>Presencial</span></div></div>'
il_cta = '<div class="lc-il"><div class="lc-bal">Qual modelo combina com o meu projeto?</div></div>'
LC = [('Escopo fechado', 'Entregáveis definidos antes do início do projeto.', il_esc),
      ('Time &amp; Materials', 'Contratação sob demanda, conforme a necessidade do projeto.', il_tm),
      ('Remoto, híbrido ou presencial', 'O time trabalha no formato que a sua operação pede.', il_fmt)]
contratar = r"""<!-- S10 · Modelos de contratação (referência Ledgerly: texto à esquerda e quatro cards ilustrados à direita) -->
<section class="sec lc-s" id="contratacao" aria-labelledby="lcT">
  <div class="wrap lc-g">
    <div class="lc-tx rv"><h2 class="lg-h" id="lcT">Contrate do jeito que o projeto pede</h2><p>Escolha o modelo que combina com o seu projeto e com a sua operação.</p><a class="btn btn-secondary sm" href="#contato">Solicitar proposta</a></div>
    <div class="lc-cards">""" + ''.join('<article class="lc lg-c rv"><h3>%s</h3><p>%s</p>%s</article>' % c for c in LC) + r"""<a class="lc lc-cta lg-c rv" href="mailto:comercial@rumosolucoes.com?subject=Modelo%20de%20contrata%C3%A7%C3%A3o"><h3>Ainda não sabe qual escolher?</h3><p>Um especialista ajuda você a definir o modelo.</p>""" + il_cta + '<span class="lc-seta">' + SETA + r"""</span></a></div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 07 · stack: logos espalhados sobre a grade (as cores de marca só no seletor .tech.t-x svg, regra 2.7)
def logo_h(cls):
    m = re.search(r'<span class="tech t-%s">(<svg.*?</svg>)' % cls, HOME, re.S)
    assert m, cls
    return m.group(1)
gl = lambda k: '<svg class="gl" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % I[k]
STK = [('Java', 'java', 8, 22), ('.NET', 'dotnet', 21, 56), ('Python', 'python', 30, 16), ('JavaScript', 'javascript', 13, 80), ('PHP', 'php', 36, 74),
       ('Angular', 'angular', 44, 34), ('React', 'react', 56, 64), ('COBOL', 'g:term', 4, 50), ('IBM DB2', 'g:db', 26, 36), ('SQL Server', 'g:db', 48, 88),
       ('Oracle', 'oracle', 64, 18), ('MySQL', 'mysql', 70, 50), ('MongoDB', 'mongodb', 78, 84), ('PostgreSQL', 'postgresql', 84, 30), ('AWS', 'aws', 92, 62),
       ('Google Cloud', 'googlecloud', 66, 86), ('Azure', 'g:nuvem', 96, 20), ('Docker', 'docker', 88, 92), ('Kubernetes', 'kubernetes', 76, 12)]
def tile(n, k, x, y):
    if k.startswith('g:'):
        return '<span class="tech ls-t ls-gl" style="left:%d%%;top:%d%%">%s<span class="ls-n">%s</span></span>' % (x, y, gl(k[2:]), n)
    return '<span class="tech t-%s ls-t" style="left:%d%%;top:%d%%">%s<span class="ls-n">%s</span></span>' % (k, x, y, logo_h(k), n)
stack = r"""<!-- S10b · Tecnologias (referência Ledgerly: ícones espalhados sobre uma grade, que entram em sequência) -->
<section class="sec ls-s" id="tecnologias" aria-labelledby="lsT">
  <div class="wrap">
    """ + cab('lsT', 'A stack que a sua empresa já usa', 'Do COBOL que precisa continuar rodando ao aplicativo que ainda vai ser construído.') + r"""
    <div class="ls-area rv"><span class="ls-luz" aria-hidden="true"></span>""" + ''.join(tile(*t) for t in STK) + r"""</div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 08 · números: quatro colunas com divisórias, contam ao entrar na tela
NUM = [('+', '70000', '', '+70.000', 'Demandas técnicas entregues'), ('&lt; ', '2', '%', '&lt; 2%', 'Taxa de erro em toda a operação'),
       ('', '70', '+', '70+', 'Especialistas seniores'), ('', '', '', '1997', 'Início das operações, no mainframe')]
numeros = r"""<!-- S16 · Números (referência Ledgerly: quatro colunas com divisórias) -->
<section class="sec ln-s" id="numeros" aria-label="Números da Rumo">
  <div class="wrap">
    <div class="ln-g rv">""" + ''.join('<div><b%s>%s</b><span>%s</span></div>' % ((' data-n="%s" data-pre="%s" data-suf="%s"' % (n, p, s)) if n else '', v, t) for p, n, s, v, t in NUM) + r"""</div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 09 · credenciais (no lugar dos depoimentos: a base não tem depoimento autorizado)
CRED = [('selo', 'Qualidade', 'ISO 9001:2015', 'Certificação ativa do sistema de gestão da qualidade, pela SAS Certificadora.'),
        ('coracao', 'Pessoas', 'GPTW', 'Entre as melhores empresas para trabalhar em Minas Gerais e no Brasil.'),
        ('cadeado', 'Dados', 'LGPD', 'Processos e arquiteturas em conformidade com a Lei Geral de Proteção de Dados.'),
        ('nuvem', 'Tecnologia', 'Microsoft', 'Equipe com certificações oficiais em arquitetura, desenvolvimento e cloud.')]
credenciais = r"""<!-- S16 · Credenciais (no lugar dos depoimentos da referência Ledgerly): quatro cards -->
<section class="sec lr-s" id="credenciais" aria-labelledby="lrT">
  <div class="wrap">
    """ + cab('lrT', 'Credenciais que sustentam cada entrega', 'Qualidade, pessoas e segurança de dados verificadas por certificações independentes.', ' e') + r"""
    <div class="lr-g">""" + ''.join('<article class="lr lg-c rv"><span class="lr-ic">%s</span><span class="lr-tg">%s</span><h3>%s</h3><p>%s</p></article>' % (ic(k), tg, t, d) for k, tg, t, d in CRED) + r"""</div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 10 · perguntas frequentes (padrão S13 do site), sem repetir os blocos acima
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

# ------------------------------------------------------------------ 11 · chamada final: card central com a grade de pontos e o foco de luz (padrão do site)
cta = r"""<!-- S14 · CTA final (referência Ledgerly: card central), com a grade de pontos e o foco de luz do CTA da Home -->
<section class="cs" id="contato" aria-labelledby="ctT">
  <div class="wrap">
    <div class="cs-card rv" id="csCard">
      <canvas class="cs-dots" id="csDots" aria-hidden="true"></canvas>
      <span class="cs-lt" aria-hidden="true"></span><span class="cs-veil" aria-hidden="true"></span>
      <div class="cs-in">
        <span class="micro-l">Proposta</span>
        <h2 class="h2" id="ctT">Pronto para tirar o seu projeto <span class="tone">do papel?</span></h2>
        <p class="lead">Conte o que você precisa. Um especialista da Rumo avalia o seu cenário e indica o melhor caminho.</p>
        <div class="cs-acts"><a class="btn btn-primary lg btn-luz" href="mailto:comercial@rumosolucoes.com?subject=Proposta%20de%20software%20ou%20aplicativo">Solicitar proposta """ + SETA + r"""</a><a class="link" href="mailto:comercial@rumosolucoes.com?subject=Softwares%20e%20aplicativos">Fale com um especialista """ + SETA + r"""</a></div>
      </div>
    </div>
  </div>
</section>

"""

i = T.index('<main id="top">') + len('<main id="top">'); j = T.index('</main>')
T = T[:i] + '\n\n' + hero + clientes + bento + legado + etapas + contratar + stack + numeros + credenciais + faq + cta + T[j:]

# ------------------------------------------------------------------ CSS
cores_logo = '\n'.join(sorted(set(re.findall(r'\.tech\.t-[a-z0-9]+ svg\{color:var\(--logo-[a-z0-9]+\)\}', HOME))))
css = r"""
/* ---------- Softwares e Aplicativos (2026-11-29): blocagem do ledgerly-template.framer.website no preto da Rumo ---------- */
.lg-c{position:relative;border-radius:var(--radius-panel);background:linear-gradient(160deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgba(255,255,255,.07)}
.lg-h{margin:0;font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing);font-weight:600;color:var(--fg);text-wrap:balance}
.lg-cab{display:flex;flex-direction:column;align-items:center;gap:16px;max-width:820px;margin:0 auto 56px;text-align:center}
.lg-cab p,.ll-tx p,.lc-tx p{margin:0;color:var(--fg-muted);font-size:var(--text-body);line-height:var(--text-body--line-height);max-width:560px;text-wrap:balance}
.lg-cab.e{align-items:flex-start;text-align:left;margin:0 0 48px}
.sk{display:block;height:8px;border-radius:var(--radius-pill);background:rgba(255,255,255,.08)}
.sk.w5{width:50%}.sk.w6{width:60%}.sk.w7{width:70%}.sk.w8{width:80%}

/* 01 · hero */
.lh{position:relative;overflow:hidden;isolation:isolate;background:var(--bg);padding:168px 0 120px}
.lh-dots{position:absolute;inset:0;z-index:-1;pointer-events:none;background-image:radial-gradient(circle,rgba(255,255,255,.1) 1px,transparent 1.5px);background-size:28px 28px;-webkit-mask-image:radial-gradient(52% 62% at 74% 58%,#000,transparent);mask-image:radial-gradient(52% 62% at 74% 58%,#000,transparent)}
.lh-luz{position:absolute;z-index:-1;pointer-events:none;width:960px;height:640px;right:-200px;top:140px;background:radial-gradient(closest-side,rgba(0,172,229,.13),rgba(0,172,229,0))}
.lh-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:center}
.lh-tx{grid-column:1/7;position:relative;z-index:2;display:flex;flex-direction:column;align-items:flex-start;gap:24px}
.lh-selo{display:inline-flex;align-items:center;gap:12px;font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;font-weight:600;color:var(--brand-text)}
.lh-selo::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--brand)}
.lh-h1{margin:0;font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing);font-weight:600;color:var(--fg)}
.lh-h1 span{display:block}
.lh-tx .lead{margin:0;max-width:600px;font-size:var(--text-lead);line-height:var(--text-lead--line-height);color:var(--fg-muted)}
.lh-acts{display:flex;flex-wrap:wrap;gap:12px}
.lh-nota{display:flex;align-items:center;gap:12px;font-size:var(--text-small);color:var(--fg-muted)}
.lh-nota .est{display:flex;gap:2px;color:var(--brand)}
.lh-nota .est-i{width:16px;height:16px;fill:currentColor}
.lh-nota b{font-weight:600;color:var(--fg)}
.lh-vis{grid-column:7/13;position:relative;height:540px}
.pn{position:absolute;left:40px;top:10px;width:780px;height:480px;display:grid;grid-template-columns:172px minmax(0,1fr);overflow:hidden;border-radius:var(--radius-panel);background:linear-gradient(160deg,var(--color-ink-900),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgba(255,255,255,.1),0 50px 100px -40px rgba(5,5,5,.95)}
.pn-side{display:flex;flex-direction:column;gap:2px;padding:20px 14px;box-shadow:inset -1px 0 0 var(--border)}
.pn-side span{display:flex;align-items:center;gap:10px;height:34px;padding:0 10px;border-radius:var(--radius-sm);font-size:var(--text-caption);color:var(--fg-muted)}
.pn-side span.on{background:rgba(255,255,255,.05);color:var(--fg)}
.pn-side span.on::after{content:"";margin-left:auto;width:6px;height:6px;border-radius:50%;background:var(--brand)}
.pn-side .pn-marca{height:auto;padding:0 10px 18px;font-size:var(--text-small);font-weight:600;color:var(--fg)}
.pn-marca i{width:18px;height:18px;border-radius:var(--radius-xs);background:var(--brand)}
.pn-main{min-width:0;display:flex;flex-direction:column;gap:16px;padding:20px 24px}
.pn-top{display:flex;align-items:center;gap:12px;font-size:var(--text-caption);color:var(--fg-muted)}
.pn-top b{font-size:var(--text-button);font-weight:600;color:var(--fg)}
.pn-top .pl,.pn-top .bs{display:inline-flex;align-items:center;gap:8px;height:28px;padding:0 12px;border-radius:var(--radius-pill);box-shadow:inset 0 0 0 1px var(--border)}
.pn-top .bs{margin-left:auto;width:190px;color:var(--fg-subtle)}
.pn-k{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.pn-kp,.pn-gr,.pn-in{border-radius:var(--radius-lg);background:rgba(255,255,255,.02);box-shadow:inset 0 0 0 1px var(--border)}
.pn-kp{display:flex;flex-direction:column;gap:4px;padding:14px 16px}
.pn-kp span,.pn-kp em{font-size:var(--text-caption);font-style:normal;color:var(--fg-muted)}
.pn-kp b{font-size:var(--text-h4);font-weight:600;color:var(--fg)}
.pn-kp em{color:var(--brand-text)}
.pn-row{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:12px}
.pn-gr,.pn-in{display:flex;flex-direction:column;gap:10px;padding:14px 16px;min-width:0}
.pn-gt{display:flex;justify-content:space-between;align-items:baseline;font-size:var(--text-caption);color:var(--fg-muted)}
.pn-gt b{font-size:var(--text-small);font-weight:600;color:var(--fg)}
.pn-svg{flex:1;width:100%;min-height:0;color:var(--brand)}
.pn-gl{fill:none;stroke:rgba(255,255,255,.06);stroke-width:1;vector-effect:non-scaling-stroke}
.pn-ln{fill:none;stroke:var(--brand);stroke-width:2;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset calc(var(--dur-cinematic) * 1.5) var(--ease-out) var(--dur-slow)}
.lh-vis.in .pn-ln{stroke-dashoffset:0}
.pn-ms{display:flex;justify-content:space-between;font-size:var(--text-caption);color:var(--fg-subtle)}
.pn-it{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:9px 0;font-size:var(--text-caption);color:var(--fg);box-shadow:inset 0 -1px 0 var(--border)}
.pn-it:last-child{box-shadow:none}
.pn-it em{display:inline-flex;align-items:center;gap:6px;font-style:normal;color:var(--fg-muted)}
.pn-it em::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--color-neon-green)}
.fn{position:absolute;left:28px;bottom:-34px;z-index:2;width:222px;height:440px;padding:8px;border-radius:calc(var(--radius-panel) * 1.5);background:var(--color-ink-800);box-shadow:inset 0 0 0 1px rgba(255,255,255,.16),0 40px 80px -24px rgba(5,5,5,.95);transform:rotate(-8deg)}
.fn-tela{height:100%;display:flex;flex-direction:column;gap:12px;padding:12px 14px;overflow:hidden;border-radius:calc(var(--radius-panel) * 1.2);background:var(--color-ink-950)}
.fn-st{display:flex;justify-content:space-between;align-items:center;font-size:var(--text-caption);color:var(--fg)}
.fn-st i{width:18px;height:8px;border-radius:var(--radius-xs);box-shadow:inset 0 0 0 1px var(--fg-muted)}
.fn-top{display:flex;justify-content:space-between;align-items:center}
.fn-top b{font-size:var(--text-button);font-weight:600;color:var(--fg)}
.fn-av{width:26px;height:26px;border-radius:50%;background:linear-gradient(135deg,var(--brand),var(--color-ink-700))}
.fn-card{display:flex;flex-direction:column;gap:8px;padding:14px;border-radius:var(--radius-lg);background:radial-gradient(120% 90% at 100% 100%,rgba(0,172,229,.45),rgba(0,172,229,0) 60%),var(--color-ink-850);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)}
.fn-card b{font-size:var(--text-small);font-weight:600;color:var(--fg)}
.fn-cap{font-size:var(--text-caption);color:var(--fg-muted)}
.fn-pr{display:grid;grid-template-columns:repeat(4,1fr);gap:4px}
.fn-pr i{height:4px;border-radius:var(--radius-pill);background:rgba(255,255,255,.12)}
.fn-pr i.ok{background:var(--brand)}
.fn-li{display:flex;justify-content:space-between;align-items:center;padding:8px 0;font-size:var(--text-caption);color:var(--fg);box-shadow:inset 0 -1px 0 var(--border)}
.fn-li span{display:inline-flex;align-items:center;gap:8px}
.fn-li span i{width:22px;height:22px;border-radius:var(--radius-sm);background:rgba(255,255,255,.06)}
.fn-li em{font-style:normal;color:var(--fg-muted)}
.fn-bt{margin-top:auto;display:grid;place-items:center;height:36px;border-radius:var(--radius-pill);background:var(--brand);color:var(--on-brand);font-size:var(--text-caption);font-weight:600}
.fn-tab{display:flex;justify-content:space-around;padding-top:6px}
.fn-tab i{width:18px;height:18px;border-radius:var(--radius-xs);background:rgba(255,255,255,.1)}
.fn-tab i.on{background:var(--brand)}

/* 02 · faixa de logos */
.lg-cli{padding:24px 0 8px;background:var(--bg)}
.lg-cli-t{margin:0 0 24px;text-align:center;font-size:var(--text-small);color:var(--fg-muted)}
.mq{overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent);mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent)}
.mq-t{display:flex;width:max-content;margin:0;padding:0;list-style:none;animation:mq calc(var(--dur-cinematic) * 28) linear infinite}
.mq:hover .mq-t{animation-play-state:paused}
.mq-t li{display:grid;place-items:center;width:200px;height:72px;flex:none}
.mq-t img{width:auto;height:28px;filter:brightness(0) invert(1);opacity:.5;transition:opacity var(--dur-fast)}
.mq-t li:hover img{opacity:.95}
@keyframes mq{to{transform:translateX(-50%)}}

/* 03 · bento */
.lb-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:var(--gutter)}
.lb{grid-column:span 7;display:flex;flex-direction:column;min-height:440px;overflow:hidden;transition:transform var(--dur-base) var(--ease-out),box-shadow var(--dur-base) var(--ease-out)}
.lb.n{grid-column:span 5}
.lb:hover{transform:translateY(-4px);box-shadow:inset 0 0 0 1px rgba(127,216,245,.22),0 30px 60px -30px rgba(0,172,229,.35)}
.lb-tx{display:flex;flex-direction:column;gap:8px;padding:32px 32px 0}
.lb-tx h3,.lc h3,.lr h3,.le h3{margin:0;font-size:var(--text-h4);line-height:var(--text-h4--line-height);letter-spacing:var(--text-h4--letter-spacing);font-weight:600;color:var(--fg)}
.lb-tx p,.lc p,.lr p,.le p{margin:0;max-width:440px;font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--fg-muted)}
.lb-il{position:relative;flex:1;min-height:260px;margin-top:24px}
.il-app{display:flex;justify-content:center;align-items:flex-end;gap:28px;overflow:hidden}
.lb-cel{position:relative;width:150px;height:250px;margin-bottom:-40px;padding:8px;border-radius:calc(var(--radius-panel) * 1.2);background:var(--color-ink-800);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14)}
.lb-cel.c1{transform:translateY(-16px)}
.lb-ct{height:100%;display:flex;flex-direction:column;gap:10px;padding:26px 12px;border-radius:var(--radius-panel);background:var(--color-ink-950)}
.lb-so{position:absolute;left:50%;top:-30px;transform:translateX(-50%);font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--fg-muted)}
.lb-hero{height:64px;border-radius:var(--radius-md);background:radial-gradient(100% 100% at 100% 100%,rgba(0,172,229,.5),rgba(0,172,229,0) 70%),var(--color-ink-850)}
.lb-cg{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.lb-cg span{height:44px;border-radius:var(--radius-md);background:rgba(255,255,255,.05)}
.lb-chip{align-self:center;margin-bottom:40px;padding:8px 14px;border-radius:var(--radius-pill);background:var(--color-ink-850);box-shadow:inset 0 0 0 1px rgba(127,216,245,.3);font-size:var(--text-caption);color:var(--brand-text);white-space:nowrap}
.il-web{padding:0 0 0 32px;overflow:hidden}
.lb-nav{position:absolute;left:32px;right:-40px;top:0;bottom:-30px;border-radius:var(--radius-lg) 0 0 0;background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)}
.lb-bar{display:flex;align-items:center;gap:6px;height:36px;padding:0 14px;box-shadow:inset 0 -1px 0 var(--border)}
.lb-bar i{width:8px;height:8px;border-radius:50%;background:rgba(255,255,255,.14)}
.lb-bar span{margin-left:12px;padding:3px 10px;border-radius:var(--radius-pill);background:rgba(255,255,255,.04);font-size:var(--text-caption);color:var(--fg-subtle)}
.lb-wc{display:flex;flex-direction:column;gap:14px;padding:20px}
.lb-wk{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.lb-wk span{height:52px;border-radius:var(--radius-md);background:rgba(255,255,255,.04);box-shadow:inset 0 0 0 1px var(--border)}
.lb-wb{display:flex;align-items:flex-end;gap:10px;height:90px}
.lb-wb i{flex:1;border-radius:var(--radius-xs) var(--radius-xs) 0 0;background:linear-gradient(180deg,var(--brand),rgba(0,172,229,.15))}
.il-int{margin:24px 32px 32px}
.lb-hub{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.lb-hub .fio{fill:none;stroke:rgba(127,216,245,.45);stroke-width:1.5;stroke-dasharray:1;stroke-dashoffset:1;vector-effect:non-scaling-stroke;transition:stroke-dashoffset var(--dur-cinematic) var(--ease-out) var(--dur-base)}
.lb.in .lb-hub .fio{stroke-dashoffset:0}
.lb-no{position:absolute;transform:translate(-50%,-50%);padding:8px 14px;border-radius:var(--radius-pill);background:var(--color-ink-850);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12);font-size:var(--text-caption);color:var(--fg);white-space:nowrap}
.lb-no.c{left:50%;top:48%;display:grid;place-items:center;width:56px;height:56px;padding:0;border-radius:50%;background:var(--brand);color:var(--on-brand);box-shadow:0 0 0 8px rgba(0,172,229,.12),0 0 40px -6px rgba(0,172,229,.7)}
.lb-no.c .ico{width:22px;height:22px}
.il-sq{display:flex;flex-direction:column;gap:20px;padding:0 32px 32px}
.lb-pap{display:flex;gap:8px}
.lb-pap span{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--color-ink-850);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12);font-family:var(--font-mono);font-size:var(--text-label);color:var(--fg)}
.lb-pap span:first-child{background:var(--brand);color:var(--on-brand);box-shadow:none}
.lb-kb{flex:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.lb-col{display:flex;flex-direction:column;gap:8px;padding:12px;border-radius:var(--radius-lg);background:rgba(255,255,255,.02);box-shadow:inset 0 0 0 1px var(--border)}
.lb-col b{font-size:var(--text-caption);font-weight:500;color:var(--fg-muted)}
.lb-col span{padding:10px 12px;border-radius:var(--radius-md);background:var(--color-ink-850);font-size:var(--text-caption);color:var(--fg)}
.lb-col:last-child span{box-shadow:inset 2px 0 0 var(--color-neon-green)}

/* 04 · legado */
.ll-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:center}
.ll-il{grid-column:1/7;height:460px;overflow:hidden}
.ll-pasta{position:absolute;left:10%;right:10%;top:64px;bottom:56px}
.ll-f{position:absolute;top:0;width:58%;height:220px;display:flex;flex-direction:column;gap:8px;padding:18px 20px;border-radius:var(--radius-lg);background:var(--color-ink-850);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1),0 20px 40px -20px rgba(5,5,5,.9);transition:transform var(--dur-slow) var(--ease-out)}
.ll-f b{font-family:var(--font-mono);font-size:var(--text-small);font-weight:500;color:var(--fg)}
.ll-f pre{margin:0;font-family:var(--font-mono);font-size:var(--text-caption);line-height:1.6;color:var(--fg-muted);white-space:pre}
.ll-f.f1{left:0;transform:translateY(14px) rotate(-7deg)}
.ll-f.f2{left:21%;transform:translateY(-8px)}
.ll-f.f3{right:0;transform:translateY(12px) rotate(7deg)}
.ll-il:hover .ll-f.f1{transform:translateY(-10px) rotate(-9deg)}
.ll-il:hover .ll-f.f2{transform:translateY(-30px)}
.ll-il:hover .ll-f.f3{transform:translateY(-12px) rotate(9deg)}
.ll-tg{align-self:flex-start;padding:3px 10px;border-radius:var(--radius-pill);background:rgba(255,255,255,.06);font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--fg-muted)}
.ll-tg.nv{background:rgba(0,172,229,.16);color:var(--brand-text)}
.ll-tb{display:flex;flex-direction:column;gap:6px}
.ll-tb i{height:10px;border-radius:var(--radius-xs);background:rgba(255,255,255,.07)}
.ll-frente{position:absolute;left:0;right:0;bottom:0;height:190px;display:flex;justify-content:space-between;align-items:flex-end;padding:24px;border-radius:var(--radius-panel);background:linear-gradient(180deg,rgba(255,255,255,.08),rgba(255,255,255,.03));-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);box-shadow:inset 0 1px 0 rgba(255,255,255,.18),inset 0 0 0 1px rgba(255,255,255,.08)}
.ll-frente b{display:block;font-size:var(--text-button);font-weight:600;color:var(--fg)}
.ll-frente span{font-size:var(--text-caption);color:var(--fg-muted)}
.ll-seta{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--brand);color:var(--on-brand)}
.ll-tx{grid-column:8/13;display:flex;flex-direction:column;align-items:flex-start;gap:24px}
.ll-tx .lg-h{margin-bottom:12px}
.ll-li{display:flex;flex-direction:column;gap:20px;margin:16px 0 0;padding:0;list-style:none}
.ll-li li{display:flex;gap:16px;align-items:flex-start}
.ll-li b{display:block;font-size:var(--text-button);font-weight:600;color:var(--fg)}
.ll-li span:not(.ll-ic){font-size:var(--text-small);color:var(--fg-muted)}
.ll-ic{display:grid;place-items:center;width:40px;height:40px;flex:none;border-radius:var(--radius-md);background:var(--color-ink-850);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);color:var(--brand)}
.ll-ic .ico{width:18px;height:18px}

/* 05 · etapas */
.le-g{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--gutter);margin:0;padding:0;list-style:none}
.le-g::before,.le-g::after{content:"";position:absolute;left:calc(100% / 6);right:calc(100% / 6);top:48px;height:0;border-top:1px dashed var(--border-strong)}
.le-g::after{border-top:1px solid var(--brand);transform:scaleX(0);transform-origin:left;transition:transform calc(var(--dur-cinematic) * 2) var(--ease-out)}
.le-g.vivo::after{transform:scaleX(1)}
.le{position:relative;display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}
.le-ic{position:relative;display:grid;place-items:center;width:96px;height:96px;margin-bottom:14px;border-radius:var(--radius-panel);background:linear-gradient(160deg,var(--color-ink-900),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);color:var(--fg-muted);transition:color var(--dur-slow) var(--ease-out),box-shadow var(--dur-slow) var(--ease-out)}
.le-ic .ico{width:26px;height:26px}
.le-ic em{position:absolute;left:12px;top:9px;font-family:var(--font-mono);font-size:var(--text-label);font-style:normal;color:var(--fg-subtle)}
.le-g.vivo .le-ic{color:var(--brand);box-shadow:inset 0 0 0 1px rgba(127,216,245,.4),0 0 0 6px rgba(0,172,229,.08),0 20px 50px -20px rgba(0,172,229,.6)}
.le-g.vivo .le:nth-child(2) .le-ic{transition-delay:var(--dur-slow)}
.le-g.vivo .le:nth-child(3) .le-ic{transition-delay:calc(var(--dur-slow) * 2)}
.le p{max-width:320px}

/* 06 · contratação */
.lc-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:center}
.lc-tx{grid-column:1/6;display:flex;flex-direction:column;align-items:flex-start;gap:16px}
.lc-tx .btn{margin-top:8px}
.lc-cards{grid-column:7/13;display:grid;grid-template-columns:1fr 1fr;gap:16px}
.lc{display:flex;flex-direction:column;gap:6px;min-height:280px;padding:26px;overflow:hidden;color:inherit;text-decoration:none;transition:transform var(--dur-base) var(--ease-out),box-shadow var(--dur-base) var(--ease-out)}
.lc:hover{transform:translateY(-4px);box-shadow:inset 0 0 0 1px rgba(127,216,245,.22),0 30px 60px -30px rgba(0,172,229,.35)}
.lc-il{flex:1;display:grid;place-items:center;margin-top:18px}
.lc-ck{display:flex;flex-direction:column;gap:12px;width:80%}
.lc-ck span{display:flex;align-items:center;gap:12px}
.lc-ck i{display:grid;place-items:center;width:22px;height:22px;flex:none;border-radius:50%;background:rgba(0,172,229,.16);color:var(--brand)}
.lc-ck i .ico{width:13px;height:13px}
.lc-ck .sk{flex:none}
.lc-hr{display:flex;align-items:flex-end;gap:12px;width:80%;height:96px;box-shadow:inset 0 -1px 0 var(--border)}
.lc-hr i{flex:1;border-radius:var(--radius-xs) var(--radius-xs) 0 0;background:rgba(255,255,255,.1)}
.lc-hr i:nth-child(4){background:var(--brand)}
.lc-seg{display:flex;gap:4px;padding:4px;border-radius:var(--radius-pill);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px var(--border)}
.lc-seg span{padding:8px 14px;border-radius:var(--radius-pill);font-size:var(--text-caption);color:var(--fg-muted)}
.lc-seg span.on{background:var(--brand);color:var(--on-brand);font-weight:600}
.lc-cta{background:radial-gradient(90% 80% at 100% 100%,rgba(0,172,229,.28),rgba(0,172,229,0) 70%),linear-gradient(160deg,var(--color-ink-925),var(--color-ink-950))}
.lc-bal{max-width:85%;padding:12px 16px;border-radius:var(--radius-lg) var(--radius-lg) var(--radius-lg) var(--radius-xs);background:var(--color-ink-850);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);font-size:var(--text-caption);color:var(--fg)}
.lc-seta{position:absolute;right:20px;top:20px;display:grid;place-items:center;width:36px;height:36px;border-radius:50%;box-shadow:inset 0 0 0 1px var(--border-strong);color:var(--fg);transition:background-color var(--dur-fast),color var(--dur-fast)}
.lc-cta h3{padding-right:44px}
.lc-cta:hover .lc-seta{background:var(--brand);color:var(--on-brand);box-shadow:none}

/* 07 · stack */
.ls-area{position:relative;height:420px;overflow:hidden;border-radius:var(--radius-panel);background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:56px 56px;background-position:center;-webkit-mask-image:radial-gradient(70% 80% at 50% 50%,#000 40%,transparent);mask-image:radial-gradient(70% 80% at 50% 50%,#000 40%,transparent)}
.ls-luz{position:absolute;left:50%;top:50%;width:520px;height:320px;transform:translate(-50%,-50%);background:radial-gradient(closest-side,rgba(0,172,229,.16),rgba(0,172,229,0));pointer-events:none}
.ls-area .tech{position:absolute;display:grid;place-items:center;width:64px;height:64px;padding:0;gap:0;border-radius:var(--radius-lg);background:linear-gradient(160deg,var(--color-ink-850),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgba(255,255,255,.12),0 16px 30px -16px rgba(5,5,5,.9);font-size:0;transform:translate(-50%,-50%) scale(.6);opacity:0;transition:opacity var(--dur-base) var(--ease-out),transform var(--dur-base) var(--ease-out),box-shadow var(--dur-fast)}
.ls-area.in .tech{opacity:1;transform:translate(-50%,-50%) scale(1)}
.ls-area .tech svg{width:30px;height:30px}
.ls-area .ls-gl{color:var(--fg-muted)}
.ls-gl .gl{fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.ls-area .tech:hover{z-index:2;box-shadow:inset 0 0 0 1px rgba(127,216,245,.4),0 16px 30px -16px rgba(0,172,229,.6)}
.ls-n{position:absolute;left:50%;top:calc(100% + 8px);transform:translateX(-50%);padding:4px 10px;border-radius:var(--radius-pill);background:var(--color-ink-800);font-size:var(--text-caption);color:var(--fg);white-space:nowrap;opacity:0;pointer-events:none;transition:opacity var(--dur-fast)}
.ls-area .tech:hover .ls-n{opacity:1}

/* 08 · números */
.ln-s{padding-block:var(--section-y-tight)}
.ln-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-block:1px solid var(--border)}
.ln-g div{display:flex;flex-direction:column;align-items:center;gap:8px;padding:44px 16px;text-align:center}
.ln-g div + div{box-shadow:inset 1px 0 0 var(--border)}
.ln-g b{font-size:var(--text-h2);line-height:1;letter-spacing:var(--text-h2--letter-spacing);font-weight:600;color:var(--fg);font-variant-numeric:tabular-nums}
.ln-g span{font-size:var(--text-small);color:var(--fg-muted)}

/* 09 · credenciais */
.lr-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.lr{display:flex;flex-direction:column;align-items:flex-start;gap:8px;padding:28px;min-height:260px;transition:transform var(--dur-base) var(--ease-out),box-shadow var(--dur-base) var(--ease-out)}
.lr:hover{transform:translateY(-4px);box-shadow:inset 0 0 0 1px rgba(127,216,245,.22),0 30px 60px -30px rgba(0,172,229,.35)}
.lr-ic{display:grid;place-items:center;width:44px;height:44px;margin-bottom:auto;border-radius:var(--radius-md);background:var(--color-ink-850);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);color:var(--brand)}
.lr-ic .ico{width:20px;height:20px}
.lr-tg{margin-top:32px;font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--fg-subtle)}

/* 11 · chamada final: o card ocupa o grid sem a ampulheta de pixels da IA */
#contato .cs-card{min-height:420px}

/* responsivo */
@media (max-width:1180px){
  .lh-tx{grid-column:1/8}.lh-vis{grid-column:8/13}
  .lc-tx{grid-column:1/-1;margin-bottom:40px}.lc-cards{grid-column:1/-1}
  .lr-g{grid-template-columns:1fr 1fr}
}
@media (max-width:960px){
  .lh{padding:120px 0 72px}
  .lh-tx,.lh-vis{grid-column:1/-1}
  .lh-vis{margin-top:56px;transform:scale(.8);transform-origin:0 0;margin-bottom:-108px}
  .lb,.lb.n{grid-column:1/-1}
  .ll-il,.ll-tx{grid-column:1/-1}.ll-il{margin-bottom:48px}
  .le-g{grid-template-columns:1fr;gap:40px}.le-g::before,.le-g::after{display:none}
  .ln-g{grid-template-columns:1fr 1fr}.ln-g div:nth-child(3){box-shadow:none}.ln-g div:nth-child(n+3){border-top:1px solid var(--border)}
  .ls-area{height:auto;display:flex;flex-wrap:wrap;justify-content:center;gap:12px;padding:24px;-webkit-mask-image:none;mask-image:none}
  .ls-area .tech{position:relative;left:auto!important;top:auto!important;transform:none;opacity:1}
  .ls-area.in .tech{transform:none}
  .ls-n{display:none}
}
@media (max-width:640px){
  .lh-vis{transform:scale(.5);margin-bottom:-270px}
  .lb-tx{padding:24px 24px 0}
  .il-app{gap:12px}.lb-chip{display:none}
  .lb-kb{grid-template-columns:1fr 1fr}.lb-col:first-child{display:none}
  .ll-il{height:400px}.ll-pasta{left:6%;right:6%}
  .lc-cards,.lr-g{grid-template-columns:1fr}
  .lc,.lr{min-height:0}
}
@media (prefers-reduced-motion:reduce){
  .mq-t{animation:none;flex-wrap:wrap;width:auto;justify-content:center}.mq-t li[aria-hidden]{display:none}
  .pn-ln,.lb-hub .fio{stroke-dashoffset:0;transition:none}
  .le-g::after{transform:scaleX(1);transition:none}
  .ls-area .tech{opacity:1;transform:translate(-50%,-50%);transition:none}
}
""" + cores_logo + '\n'
T = troca(T, '</style></head>', css + '</style></head>')

# ------------------------------------------------------------------ JavaScript
js = r"""/* ---------- Softwares: números contam ao entrar na tela, no formato brasileiro ---------- */
(function contaSw(){
  const els = $$('[data-n]'); if (!els.length || reduce || !('IntersectionObserver' in window)) return;
  const fmt = new Intl.NumberFormat('pt-BR');
  const rodar = el => { const fim = +el.dataset.n, pre = el.dataset.pre || '', suf = el.dataset.suf || '', t0 = performance.now(), dur = 1400;
    const f = t => { const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3); el.textContent = pre + fmt.format(Math.round(fim * e)) + suf; if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); };
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.unobserve(e.target); rodar(e.target); } }), { threshold: .6 });
  els.forEach(el => io.observe(el));
})();

/* ---------- Softwares: as três etapas acendem em sequência uma vez, ao entrar na tela ---------- */
(function etapasSw(){
  const g = $('.le-g'); if (!g) return;
  if (reduce || !('IntersectionObserver' in window)) { g.classList.add('vivo'); return; }
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.unobserve(e.target); g.classList.add('vivo'); } }), { threshold: .5 });
  io.observe(g);
})();

/* ---------- Softwares: os logos da stack entram um a um; depois o hover responde sem atraso ---------- */
(function stackSw(){
  const a = $('.ls-area'); if (!a) return;
  const ts = $$('.ls-area .tech'); ts.forEach((t, k) => { t.style.transitionDelay = (300 + k * 60) + 'ms'; });
  const limpa = () => setTimeout(() => ts.forEach(t => { t.style.transitionDelay = ''; }), 300 + ts.length * 60 + 600);
  if (!('IntersectionObserver' in window)) return limpa();
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.unobserve(a); limpa(); } }), { threshold: .15 });
  io.observe(a);
})();

"""
T = troca(T, "/* ---------- abertura: os números contam ao entrar na tela ---------- */", js + "/* ---------- abertura: os números contam ao entrar na tela ---------- */")

io.open(os.path.join(aqui, 'modelo.html'), 'w', encoding='utf-8').write(T)
print('ok', len(T))
