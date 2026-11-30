# Monta .claude/fontes-paginas/software/modelo.html: Softwares e Aplicativos na estrutura do veylo.framer.website,
# adaptada à identidade da Rumo (preto profundo, luz ciano), com o texto da página antiga.
#   python montar.py   e depois   node gerar.mjs <raiz>
# Base: cabeça, CSS comum, menu, rodapé e JS comum vêm do modelo da página de IA.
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
I = {
 'app': '<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M12 18h.01"/>',
 'web': '<circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
 'desk': '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/>',
 'srv': '<rect x="2" y="2" width="20" height="8" rx="2"/><rect x="2" y="14" width="20" height="8" rx="2"/><path d="M6 6h.01"/><path d="M6 18h.01"/>',
 'cpu': '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/>',
 'busca': '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
 'grid': '<rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/>',
 'caixa': '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5"/><path d="M12 13v8"/>',
 'pessoas': '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6"/><path d="M16 4a4 4 0 0 1 0 8"/><path d="M22 21c0-3-2-5-5-5.5"/>',
 'graf': '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/>',
 'sino': '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10 20a2 2 0 0 0 4 0"/>',
 'faisca': '<path d="M12 3v4"/><path d="M12 17v4"/><path d="M3 12h4"/><path d="M17 12h4"/><path d="m6 6 2.5 2.5"/><path d="m15.5 15.5 2.5 2.5"/><path d="m6 18 2.5-2.5"/><path d="m15.5 8.5 2.5-2.5"/>',
}
ict = lambda k, p=' p': '<span class="ict%s">%s</span>' % (p, svg(I[k]))
selo = lambda t: '<span class="selo">%s</span>' % t

# ------------------------------------------------------------------ cabeça
T = troca(T, '<title>Inteligência Artificial · Rumo Soluções</title>', '<title>Softwares e Aplicativos · Rumo Soluções</title>')
T = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Sistemas sob medida, aplicativos mobile e web, remodelagem de sistemas legados, integrações complexas e painéis personalizados, do diagnóstico à evolução do produto.">', T, count=1)
T = re.sub(r'/\* Inteligência Artificial \(Rumo AI\):[^\n]*\*/', '/* Softwares e Aplicativos: estrutura de referência veylo.framer.website adaptada ao preto da Rumo (cards ink-925 → ink-950 sem contorno, luz ciano no lugar dos degradês pastel), grid de 12 colunas do .wrap (1440px), acento ciano (2.5). Valores em design-system/tokens.css · design system v0.8.8 */', T, count=1)

# ------------------------------------------------------------------ peças ilustradas reaproveitadas
def linhas_pedido(n=4):
    dados = [('Ana Souza', 'R$ 1.240', 'ok', 'Aprovado'), ('Monteiro Logística', 'R$ 8.900', 'and', 'Em análise'), ('Carla Siqueira', 'R$ 560', 'ok', 'Aprovado'), ('Reis Software', 'R$ 3.300', 'pen', 'Pendente')]
    return ''.join('<div class="pd"><span class="av">%s</span><b>%s</b><span class="vl">%s</span><em class="%s">%s</em></div>' % (n_[0], n_, v, c, e) for n_, v, c, e in dados[:n])
COB = ['IDENTIFICATION DIVISION.', 'PROGRAM-ID. PEDIDOS.', 'PROCEDURE DIVISION.', '  PERFORM CALCULA-TOTAL.', '  MOVE WS-TOTAL TO SAIDA.']
cob = '<pre class="cob">' + '\n'.join(COB) + '</pre>'
barras = lambda hs: '<div class="brs">' + ''.join('<i style="height:%d%%"></i>' % h for h in hs) + '</div>'


# ------------------------------------------------------------------ secoes_badaro · necessidade em etapas, pontes, modelos, tecnologias e perguntas
CLI = [('mercantil', 'Banco Mercantil'), ('santander', 'Santander'), ('bs2', 'Banco BS2'), ('ole-consignado', 'Olé Consignado'), ('mrv', 'MRV Engenharia'), ('hexagon', 'Hexagon')]
CLIENTES = ''.join('<img src="../../assets/clientes/%s.png" width="155" height="36" alt="%s" loading="lazy">' % c for c in CLI)
IE = {
 'entender': '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
 'decidir': '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2.2 5-5 2.2 2.2-5z"/>',
 'construir': '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
 'crescer': '<path d="m3 17 6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
}
CK = svg('<path d="M20 6 9 17l-5-5"/>')
SETA_B = svg('<path d="m6 9 6 6 6-6"/>')
# etapa: (id, nome, frase, [(etiquetas, título, você recebe, [entregáveis])])
ETAPAS_N = [
 ('entender', 'Entender', 'Antes de escrever uma linha de código, entendemos o seu processo e onde está o gargalo.', [
   (['Gratuito', 'Comece aqui'], 'Diagnóstico técnico', 'Um especialista avalia o seu cenário e aponta os gargalos de arquitetura, os riscos operacionais e o tamanho ideal da equipe.',
    ['Mapeamento de necessidades', 'Gargalos de arquitetura', 'Riscos operacionais', 'Dimensionamento da equipe'])]),
 ('decidir', 'Decidir', 'Com o problema claro, definimos o caminho técnico e validamos com uma primeira entrega.', [
   (['Primeira entrega'], 'Definição técnica e MVP', 'Você recebe a solução definida tecnicamente e um MVP em uso, para validar a direção antes de ampliar o investimento.',
    ['Definição técnica', 'Escopo do MVP', 'Entrega do MVP', 'Plano das próximas sprints'])]),
 ('construir', 'Construir', 'Construímos o que ainda não existe e modernizamos o que já roda, com entregas parciais a cada sprint.', [
   (['Mobile e web'], 'Aplicativos', 'Aplicativos para Android e iOS, nativos ou híbridos, e aplicações web projetadas para performance, segurança e experiência do usuário.',
    ['Android e iOS', 'Nativos ou híbridos, com React Native', 'Aplicações web responsivas', 'Integração com os sistemas da empresa']),
   (['Sob medida'], 'Softwares sob medida', 'Sistemas web e portais corporativos construídos para a realidade de cada negócio, do desktop ao servidor.',
    ['Sistemas web', 'Portais corporativos', 'Painéis e dashboards personalizados', 'Desktop, Linux e ambientes híbridos']),
   (['Modernização'], 'Remodelagem de sistemas legados', 'Modernização e refatoração de plataformas, inclusive mainframe e sistemas críticos, sem perder o que funciona.',
    ['Refatoração de código legado', 'COBOL, CICS e DB2', 'Mainframe e sistemas críticos', 'Ambientes em nuvem, com AWS e Azure']),
   (['Integração'], 'Integrações complexas', 'Os seus sistemas conversando entre si: ERPs, CRMs, APIs, sistemas legados e nuvem.',
    ['ERPs e CRMs', 'Microsserviços e APIs REST e SOAP', 'Sistemas legados', 'Nuvem'])]),
 ('crescer', 'Crescer', 'Com o sistema no ar, o trabalho continua: testes, sustentação e evolução do produto.', [
   (['Go live'], 'Testes, homologação e go live', 'Testes automatizados e homologação antes de cada publicação, para o sistema entrar no ar com segurança.',
    ['Testes automatizados', 'Homologação', 'Go live']),
   (['24/7'], 'Sustentação e evolução', 'Suporte especializado 24/7/365 com monitoramento preventivo, SLAs e evolução contínua do produto.',
    ['Suporte 24/7/365, com NOC', 'Monitoramento preventivo', 'SLAs definidos', 'Integrações futuras e novas funcionalidades'])]),
]
def card_n(tags, tit, txt, ents):
    return ('<article class="nc">' + '<div class="nc-tags">' + ''.join('<span>%s</span>' % t for t in tags) + '</div>'
            '<h4 class="h3">%s</h4><p>%s</p><details><summary>Ver entregáveis %s</summary><ul>%s</ul></details></article>'
            % (tit, txt, SETA_B, ''.join('<li>%s%s</li>' % (CK, e) for e in ents)))
etapas_html = ''.join('<div class="ne" id="%s"><div class="ne-l"><span class="ict">%s</span><h3 class="h2">%s</h3><p>%s</p><a class="btn btn-secondary" href="#contato">Quero um diagnóstico %s</a></div>'
                      '<div class="ne-r">%s</div></div>' % (i_, svg(IE[i_]), n, f, SETA, ''.join(card_n(*c) for c in cs)) for i_, n, f, cs in ETAPAS_N)
abas = ''.join('<a href="#%s" data-e="%s"%s>%s</a>' % (i_, i_, ' class="on"' if k == 0 else '', n) for k, (i_, n, _, _) in enumerate(ETAPAS_N))
necessidade = r"""<!-- S04 · Serviços por etapa (referência Badaró): barra de abas fixa; cada etapa com a coluna da esquerda fixa e as ofertas à direita -->
<section class="nec" id="necessidade" aria-labelledby="ncT">
  <div class="nec-bar"><div class="wrap"><h2 id="ncT">Qual é a necessidade da sua empresa hoje?</h2><nav aria-label="Etapas">""" + abas + r"""</nav></div></div>
  <div class="wrap">""" + etapas_html + r"""</div>
</section>

"""
pontes = r"""<!-- S10 · Outras frentes: quando o desafio não é só software -->
<section class="sec pt-s" id="outras-frentes" aria-labelledby="ptT">
  <div class="wrap pt-g">
    <div class="pt-tx rv"><h2 class="h2" id="ptT">Nem todo desafio <span class="tone">é de software.</span></h2><p>Quando o que falta é gente no time ou automação, outras frentes da Rumo entram no projeto.</p></div>
    <a class="pt-c rv" href="../terceirizacao/"><span class="micro">Terceirização</span><b class="h3">Quando falta gente no time.</b><span>Profissionais e squads alocados de 3 a 10 dias depois da definição do perfil.</span><span class="link">Conhecer a Terceirização """ + SETA + r"""</span></a>
    <a class="pt-c rv" href="../inteligencia-artificial/"><span class="micro">Inteligência Artificial</span><b class="h3">Quando o próximo passo é automatizar.</b><span>Agentes de IA integrados ao ERP, ao CRM e aos sistemas que a empresa já usa.</span><span class="link">Conhecer a Rumo AI """ + SETA + r"""</span></a>
  </div>
</section>

"""
MODS = [('Squad dedicada', 'Equipe multidisciplinar completa, com SM, PO, devs front e back, QA e DevOps, para o projeto de ponta a ponta.'),
        ('Especialistas alocados', 'Desenvolvedores, arquitetos, DBAs, QA e tech leads integrados à sua equipe, com acompanhamento contínuo.'),
        ('Projeto sob medida', 'A Rumo conduz o projeto inteiro, com entregáveis definidos desde o início.')]
modelos = r"""<!-- S10 · Modelos de contratação (referência Badaró) -->
<section class="sec md-s" id="modelos" aria-labelledby="mdT">
  <div class="wrap">
    <div class="md-cab rv"><h2 class="h2" id="mdT">A etapa define o que será feito. <span class="tone">O modelo define como trabalhamos juntos.</span></h2><p>Os serviços acima podem ser contratados de três formas. O que muda é o quanto o escopo já está definido e quanto da condução fica com a Rumo.</p></div>
    <div class="md-g">""" + ''.join('<article class="md-c rv"><span class="n">%02d</span><h3 class="h3">%s</h3><p>%s</p><a class="link" href="#contato">Conversar sobre este modelo %s</a></article>' % (k + 1, t, d, SETA) for k, (t, d) in enumerate(MODS)) + r"""</div>
  </div>
</section>

"""
def logo_h(cls):
    m = __import__('re').search(r'<span class="tech t-%s">(<svg.*?</svg>)' % cls, HOME, __import__('re').S)
    assert m, cls
    return m.group(1)
GL2 = {'term': '<path d="m4 17 6-6-6-6"/><path d="M12 19h8"/>', 'db': '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
       'nuvem': '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>', 'cod': '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
       'api': '<path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/>', 'infra': '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>'}
TECS2 = [('Java', 'java'), ('.NET', 'dotnet'), ('C#', 'g:cod'), ('Python', 'python'), ('JavaScript', 'javascript'), ('TypeScript', 'g:cod'),
         ('PHP', 'php'), ('Angular', 'angular'), ('React', 'react'), ('COBOL', 'g:term'), ('CICS', 'g:term'), ('SQL Server', 'g:db'),
         ('Oracle', 'oracle'), ('IBM DB2', 'g:db'), ('MySQL', 'mysql'), ('MongoDB', 'mongodb'), ('PostgreSQL', 'postgresql'), ('AWS', 'aws'),
         ('Google Cloud', 'googlecloud'), ('Azure', 'g:nuvem'), ('Docker', 'docker'), ('Kubernetes', 'kubernetes'), ('Terraform', 'g:infra'), ('APIs REST e SOAP', 'g:api')]
cel = lambda n, k: '<li>%s<span>%s</span></li>' % (('<svg class="gl" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % GL2[k[2:]]) if k.startswith('g:') else logo_h(k), n)
tecs2 = r"""<!-- S10b · Tecnologias (referência Badaró): grade com divisórias, logos em cinza que acendem no hover -->
<section class="sec tg-s" id="tecnologias" aria-labelledby="tgT">
  <div class="wrap">
    <div class="tg-cab rv"><h2 class="h2" id="tgT">Tecnologias que usamos</h2><p>Do COBOL que precisa continuar rodando ao aplicativo que ainda vai ser construído. A escolha vem da sua necessidade.</p></div>
    <ul class="tg rv">""" + ''.join(cel(n, k) for n, k in TECS2) + r"""</ul>
  </div>
</section>

"""
PM = '<span class="pm" aria-hidden="true">' + svg('<path d="M12 5v14"/><path d="M5 12h14"/>') + '</span>'
PERG = [('O diagnóstico tem custo?', 'Não. É uma avaliação prévia sem custo, feita antes de qualquer contratação formal.'),
        ('A equipe trabalha remota ou presencial?', 'Os dois. O trabalho pode ser 100% remoto, presencial ou híbrido, conforme a operação da sua empresa.'),
        ('Como o projeto é cobrado?', 'Em Time & Materials, sob demanda, ou em escopo fechado, com entregáveis predefinidos.')]
faq2 = (r"""<!-- S13 · Perguntas frequentes (padrão do site) -->
<section class="sec" id="faq" aria-labelledby="fqT">
  <div class="wrap">
    <div class="cab-e rv"><h2 class="h2" id="fqT">Perguntas frequentes</h2><p>Não achou a sua? Escreva para o time e um especialista responde.</p><a class="link" href="mailto:comercial@rumosolucoes.com">comercial@rumosolucoes.com """ + SETA + r"""</a></div>
    <div class="faq rv">""" + ''.join('<div class="qa"><h3><button class="qa-q" type="button" aria-expanded="false" aria-controls="fa%d">%s%s</button></h3><div class="qa-a" id="fa%d" role="region"><div><p>%s</p></div></div></div>' % (k, q, PM, k, r) for k, (q, r) in enumerate(PERG)) + r"""</div>
  </div>
</section>

""")

# ------------------------------------------------------------------ 1 · hero (referência wild-hours): foto à esquerda que revela código sob o cursor, texto à direita
CODIGO = [
 'IDENTIFICATION DIVISION.', 'PROGRAM-ID. PEDIDOS.', 'PROCEDURE DIVISION.', '    PERFORM CALCULA-TOTAL UNTIL FIM-ARQUIVO.', '    MOVE WS-TOTAL TO SAIDA-TOTAL.',
 'public async Task<Pedido> CriarAsync(PedidoDto dto) {', '    var pedido = Pedido.De(dto, _relogio.Agora);', '    await _repositorio.SalvarAsync(pedido);',
 '    await _erp.SincronizarAsync(pedido.Id);', '    return pedido;', '}',
 'export function useEstoque(id: string) {', '  return useQuery(["estoque", id], () => api.get(`/estoque/${id}`));', '}',
 'const total = itens.reduce((s, i) => s + i.preco * i.qtd, 0);', 'await crm.oportunidades.atualizar({ id, etapa: "proposta" });',
 'SELECT cliente, SUM(valor) FROM pedidos GROUP BY cliente;', 'def prever_demanda(serie): return modelo.predict(serie[-90:])',
 'kubectl rollout status deploy/api-pedidos', 'terraform apply -var="ambiente=producao"', '<PainelVendas periodo="90d" meta={1200000} />',
]
codigo = ('\n'.join(CODIGO) + '\n') * 3
SETA_D = svg('<path d="M12 5v14"/><path d="m19 12-7 7-7-7"/>')
NUMS = [('5', 'Plataformas atendidas'), ('21', 'Linguagens e ferramentas'), ('5', 'Etapas, do diagnóstico à evolução')]
nums = ''.join('<div><b>%s</b><span>%s</span></div>' % n for n in NUMS)
hero = r"""<!-- S02 · Hero de página interna (referência wild-hours, espelhada): foto real à esquerda, com código revelado sob o cursor; texto, CTAs e números à direita -->
<section class="rh" id="hero" aria-labelledby="thT">
  <div class="rh-foto" id="rhFoto">
    <img src="../../assets/softwares/hero.webp" width="1440" height="900" alt="Desenvolvedor da Rumo diante de um monitor com código" fetchpriority="high">
    <pre class="rh-cod" id="rhCod" aria-hidden="true">""" + codigo.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;') + r"""</pre>
  </div>
  <div class="wrap">
    <div class="rh-tx">
      <span class="rh-olho rh-capa rv">Softwares e aplicativos</span>
      <h1 class="h1 rh-h1 rv" id="thT"><span class="ln">Projetos sob medida,</span><span class="ln">remodelagem de legados</span><span class="ln">e integração de serviços.</span></h1>
      <p class="lead rv">Desenvolvemos sistemas e aplicativos totalmente sob medida, modernizamos tecnologias legadas e integramos plataformas para impulsionar a eficiência e a evolução do seu negócio.</p>
      <div class="rh-acts rv"><a class="btn btn-primary btn-luz sm" href="#contato">Solicitar proposta """ + SETA + r"""</a><a class="btn btn-secondary sm" href="mailto:comercial@rumosolucoes.com?subject=Softwares%20e%20aplicativos">Fale com um especialista</a></div>
      <div class="rh-ind rv"><div><b>+70.000</b><span>Demandas entregues</span></div><div><b>&lt; 2%</b><span>Taxa de erro</span></div><div><b>70+</b><span>Especialistas</span></div><div><b>5.0</b><span>Nota no Google</span></div></div>
    </div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 2 · tela grande de um sistema + plataformas (Veylo: dashboard + 3 pontos)
menu_sis = ''.join('<span%s>%s%s</span>' % (' class="on"' if k == 0 else '', svg(I[c]), t) for k, (c, t) in enumerate([('grid', 'Painel'), ('caixa', 'Pedidos'), ('pessoas', 'Clientes'), ('graf', 'Relatórios')]))
kpis = ''.join('<div class="kp"><span>%s</span><b>%s</b><em>%s</em></div>' % k for k in [('Pedidos no mês', '3.482', '+9%'), ('Receita', 'R$ 1,2 mi', '+18%'), ('Entregas no prazo', '97%', '+2 p.p.')])
area = ('<svg class="area" viewBox="0 0 600 180" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="gArea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="currentColor" stop-opacity=".35"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></linearGradient></defs>'
        '<path class="ar" d="M0 150 C60 140 90 110 150 112 S240 70 300 84 S400 40 460 52 S560 20 600 24 L600 180 L0 180Z" fill="url(#gArea)"/><path class="ln" d="M0 150 C60 140 90 110 150 112 S240 70 300 84 S400 40 460 52 S560 20 600 24" fill="none" stroke="currentColor" stroke-width="2.5"/></svg>')
PLAT = [('app', 'Mobile', 'iOS, Android e multiplataforma'), ('web', 'Web', 'Sistemas e aplicações responsivas'), ('desk', 'Desktop', 'Sistemas operacionais e servidores'),
        ('srv', 'Linux e ambientes híbridos', ''), ('cpu', 'Mainframe e sistemas críticos', '')]
plats = ''.join('<li class="acende">%s<b>%s</b>%s</li>' % (ict(c), t, ('<span>%s</span>' % d) if d else '') for c, t, d in PLAT)
tela = r"""<!-- S07 · Produto em destaque (referência Veylo): a tela de um sistema sob medida num painel de luz ciano, e as plataformas logo abaixo -->
<section class="sec vt" id="sistema" aria-labelledby="plT">
  <div class="wrap">
    <div class="vt-painel rv" id="vtPainel">
      <div class="vt-jan" id="vtJan" aria-hidden="true">
        <aside class="vt-menu"><span class="marca"><i></i>Sua empresa</span>""" + menu_sis + r"""</aside>
        <div class="vt-main">
          <div class="vt-top"><b>Painel</b><span class="busca">""" + svg(I['busca']) + r"""Buscar pedidos, clientes…</span><span class="ico-s">""" + svg(I['sino']) + r"""</span><span class="eu">EC</span></div>
          <div class="vt-kpis">""" + kpis + r"""</div>
          <div class="vt-grid">
            <div class="vt-c"><div class="vt-ct"><span>Receita por semana</span><em>últimos 90 dias</em></div>""" + area + r"""</div>
            <div class="vt-c"><div class="vt-ct"><span>Pedidos recentes</span><em>hoje</em></div>""" + linhas_pedido(4) + r"""</div>
          </div>
        </div>
      </div>
    </div>
    <h2 class="sr-only" id="plT">Atuação em múltiplas plataformas e sistemas</h2>
    <ul class="vt-plat rv" aria-labelledby="plT">""" + plats + r"""</ul>
  </div>
</section>

"""

# ------------------------------------------------------------------ 3 · bento 3 + 2 com mini-interfaces (Veylo: features)
NOS = [('ERP', 60, 48), ('CRM', 300, 48), ('APIs', 40, 150), ('Legado', 320, 150), ('Nuvem', 180, 196)]
hub = ('<svg class="hub" viewBox="0 0 360 230" aria-hidden="true">' + ''.join('<path class="fio" d="M180 120 L%d %d"/>' % (x, y) for _, x, y in NOS) +
       '<g class="no cen" transform="translate(180 120)"><rect x="-62" y="-22" width="124" height="44" rx="12"/><text y="5">Seu sistema</text></g>' +
       ''.join('<g class="no" transform="translate(%d %d)"><rect x="-38" y="-17" width="76" height="34" rx="10"/><text y="5">%s</text></g>' % (x, y, n) for n, x, y in NOS) + '</svg>')
il_sis = ('<div class="il il-sis"><div class="fm"><span class="lb">Cliente</span><span class="in"><i class="esc">Monteiro Logística</i></span><span class="lb">Prazo de entrega</span><span class="in"><i>5 dias úteis</i></span>'
          '<div class="tg"><span class="sw on"><i></i></span>Aviso automático ao cliente</div><span class="m-btn">Salvar pedido</span></div></div>')
il_leg = ('<div class="il il-leg"><div class="lg-a">' + cob + '</div><span class="lg-s">' + SETA + '</span><div class="lg-b"><div class="kp"><span>Total do pedido</span><b>R$ 12.480</b></div><div class="kp"><span>Itens</span><b>24</b></div></div></div>')
il_int = '<div class="il il-int">' + hub + '</div>'
il_app = ('<div class="il il-app"><div class="ap-web"><div class="m-bar"><i></i><i></i><i></i><span>app.suaempresa.com.br</span></div><div class="ap-wc"><span class="sk-h"></span><div class="sk-g"><span></span><span></span><span></span></div><span class="sk w8"></span><span class="sk w5"></span></div></div>'
          '<div class="ap-fone"><div class="ap-fc"><span class="sk-h"></span><span class="sk w8"></span><span class="sk w5"></span><span class="sk-c"></span><span class="m-btn">Confirmar</span></div></div></div>')
il_dash = ('<div class="il il-dash"><div class="ds-k"><div class="kp"><span>Receita do mês</span><b>R$ 1,2 mi</b><em>+18%</em></div><div class="kp"><span>Pedidos</span><b>3.482</b><em>+9%</em></div></div>'
           '<div class="ds-g"><div class="gauge"><div class="g-arc"><svg viewBox="0 0 120 70" aria-hidden="true"><path class="g0" d="M10 60 A50 50 0 0 1 110 60"/><path class="g1" d="M10 60 A50 50 0 0 1 110 60"/></svg><b>97%</b></div><span>no prazo</span></div>' + barras([38, 52, 46, 66, 58, 80, 72, 90]) + '</div></div>')
SERV = [('il-sis', il_sis, 'Sistemas sob medida', 'Construídos para a realidade de cada negócio.'),
        ('il-leg', il_leg, 'Remodelagem de sistemas legados', 'Modernizamos plataformas sem perder o que funciona.'),
        ('il-int', il_int, 'Integrações complexas', 'Integramos ERPs, CRMs, APIs, sistemas legados e nuvem.'),
        ('il-app', il_app, 'Aplicativos mobile e web', 'Projetados para performance, segurança e experiência do usuário.'),
        ('il-dash', il_dash, 'Painéis e dashboards personalizados', 'Transformamos dados em decisões.')]
bento = ''.join('<article class="bt %s rv">%s<div class="bt-tx"><h3 class="h4">%s</h3><p>%s</p></div></article>' % ('l' if k > 2 else '', il, t, d) for k, (_, il, t, d) in enumerate(SERV))
servicos = r"""<!-- S04 · Serviços (referência Veylo: features em bento 3 + 2): cada card com uma tela ilustrativa -->
<section class="sec" id="servicos-sw" aria-labelledby="svT">
  <div class="wrap">
    <div class="cab-c rv">""" + selo('O que desenvolvemos') + r"""<h2 class="h2" id="svT">Desenvolvimento completo <span class="tone">para cada fase da sua jornada digital</span></h2></div>
    <div class="bento" id="bento">""" + bento + r"""</div>
    <p class="nota-c rv">Telas ilustrativas · <a class="link" href="#contato">Quero saber mais """ + SETA + r"""</a></p>
  </div>
</section>

"""

# ------------------------------------------------------------------ 4 · tecnologias flutuando em volta do título (Veylo: integrations)
def logo_home(cls):
    m = re.search(r'<span class="tech t-%s">(<svg.*?</svg>)' % cls, HOME, re.S)
    assert m, cls
    return m.group(1)
GL = {'term': '<path d="m4 17 6-6-6-6"/><path d="M12 19h8"/>', 'db': '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
      'nuvem': '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>', 'cod': '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
      'api': '<path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/>', 'infra': '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
      'ia': I['faisca']}
gl = lambda g: '<svg class="gl" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % GL[g]
# (nome, categoria, logo da Home ou ícone genérico, posição esquerda %, topo %, giro)
TILES = [('.NET', 'back', 'dotnet', 4, 10, -8), ('JavaScript', 'back', 'javascript', 16, 3, 5), ('C#', 'back', 'g:cod', 24, 24, 6), ('Python', 'back', 'python', 6, 36, 4), ('TypeScript', 'back', 'g:cod', 18, 50, -4),
         ('COBOL', 'back', 'g:term', 5, 64, -6), ('Angular', 'front', 'angular', 22, 74, 7), ('React', 'front', 'react', 9, 88, -3), ('IA aplicada', 'ia', 'g:ia', 24, 97, -6),
         ('Docker', 'devops', 'docker', 78, 5, 6), ('Azure', 'cloud', 'g:nuvem', 92, 12, 8), ('Kubernetes', 'devops', 'kubernetes', 82, 27, -7), ('AWS', 'cloud', 'aws', 95, 38, -4), ('Terraform', 'devops', 'g:infra', 77, 46, 3),
         ('SQL Server', 'db', 'g:db', 91, 57, 6), ('APIs REST e SOAP', 'int', 'g:api', 78, 70, 5), ('MySQL', 'db', 'mysql', 94, 78, -5), ('DB2', 'db', 'g:db', 82, 92, 4)]
tiles = ''
for n, cat, lg, x, y, r in TILES:
    ic = gl(lg[2:]) if lg.startswith('g:') else logo_home(lg)
    cls = '' if lg.startswith('g:') else ' t-' + lg
    tiles += '<span class="tl%s" data-c="%s" data-r="%d" style="left:%d%%;top:%d%%">%s<small>%s</small></span>' % (cls, cat, r, x, y, ic, n)
CATS = [('back', 'Back-end e frameworks', '.NET Core, C#, Python, COBOL, CICS, JavaScript, TypeScript'), ('front', 'Front-end', 'Angular, React, React Native'),
        ('devops', 'DevOps e infraestrutura', 'Docker, Kubernetes, Terraform, Ansible, Puppet'), ('db', 'Bancos de dados', 'SQL Server, MySQL, DB2'),
        ('cloud', 'Cloud', 'Amazon AWS, Microsoft Azure'), ('int', 'Integração', 'APIs REST e SOAP'), ('ia', 'Inteligência artificial', 'IA aplicada a soluções e automações inteligentes')]
chips = ''.join('<button class="ch" type="button" data-c="%s" title="%s">%s</button>' % (c, d, t) for c, t, d in CATS)
tecs = r"""<!-- S10b · Tecnologias (referência Veylo: integrations): logos flutuando em volta do título; cada categoria acende as suas -->
<section class="sec vi" id="tecnologias" aria-labelledby="tcT">
  <div class="wrap">
    <div class="vi-palco" id="viPalco">
      <div class="vi-tiles" aria-hidden="true">""" + tiles + r"""</div>
      <div class="vi-txt rv">""" + selo('Tecnologias') + r"""<h2 class="h2" id="tcT">Trabalhamos com as principais linguagens, frameworks e ferramentas do mercado</h2>
        <div class="vi-chips" role="group" aria-label="Categorias de tecnologia">""" + chips + r"""</div>
        <p class="vi-desc" id="viDesc" aria-live="polite">Passe o cursor sobre uma categoria para ver as tecnologias.</p>
      </div>
    </div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 5 · como trabalhamos: linha vertical numerada, lados alternados (Veylo: process)
v1 = '<div class="pv pv-lista"><div class="pv-t">Mapeamento de necessidades</div>' + ''.join('<span class="it">%s%s</span>' % (CHK, t) for t in ['Processos atuais', 'Sistemas envolvidos', 'Prioridades do negócio']) + '</div>'
v2 = '<div class="pv pv-tog"><div class="pv-t">Escopo do MVP</div>' + ''.join('<span class="it">%s<i class="sw%s"><i></i></i></span>' % (t, ' on' if on else '') for t, on in [('Cadastro de clientes', 1), ('Pedidos', 1), ('Relatórios', 0)]) + '</div>'
v3 = '<div class="pv pv-spr"><div class="pv-t">Entregas parciais</div>' + ''.join('<span class="it"><b>%s</b><span class="br"><i style="width:%d%%"></i></span><em>%s</em></span>' % (t, w, e) for t, w, e in [('Sprint 1', 100, 'entregue'), ('Sprint 2', 100, 'entregue'), ('Sprint 3', 60, 'em andamento')]) + '</div>'
v4 = '<div class="pv pv-go"><div class="pv-t">Pronto para o go live</div>' + ''.join('<span class="it">%s%s<em>%s</em></span>' % (CHK, t, e) for t, e in [('Testes automatizados', '128/128'), ('Homologação', 'aprovada'), ('Publicação', 'concluída')]) + '</div>'
v5 = ('<div class="pv pv-ev"><div class="pv-t">Evolução do produto</div><svg viewBox="0 0 300 110" aria-hidden="true"><path d="M0 96 C50 90 70 70 110 72 S170 40 210 44 S270 14 300 10" fill="none" stroke="currentColor" stroke-width="2.5"/></svg>'
      '<span class="pv-tag">' + svg('<path d="M12 5v14"/><path d="M5 12h14"/>') + 'Nova integração</span></div>')
ETAPAS = [('Diagnóstico', 'Diagnósticos e mapeamento de necessidades.', v1), ('MVP', 'Definição técnica e entrega do MVP.', v2),
          ('Sprints', 'Desenvolvimento ágil com entregas parciais, em sprints.', v3), ('Go live', 'Testes automatizados, homologação e go live.', v4),
          ('Evolução', 'Suporte contínuo, integrações futuras e evolução do produto.', v5)]
passos = ''.join('<li class="vp%s"><div class="vp-tx rv"><span class="n">%02d</span><h3 class="h3">%s</h3><p>%s</p></div><span class="vp-no" aria-hidden="true">%d</span><div class="vp-vis rv" aria-hidden="true">%s</div></li>'
                 % (' inv' if k % 2 else '', k + 1, t, d, k + 1, v) for k, (t, d, v) in enumerate(ETAPAS))
processo = r"""<!-- S05 · Narrativa (referência Veylo: process): linha vertical numerada que acende ao rolar, texto e tela em lados alternados -->
<section class="sec" id="como-funciona" aria-labelledby="hwT">
  <div class="wrap">
    <div class="cab-c rv">""" + selo('Como trabalhamos') + r"""<h2 class="h2" id="hwT">Um processo estruturado, adaptável <span class="tone">e com entregas contínuas</span></h2></div>
    <ol class="vps" id="vps"><span class="vps-linha" aria-hidden="true"><i id="vpsLuz"></i></span>""" + passos + r"""</ol>
  </div>
</section>

"""

# ------------------------------------------------------------------ 6 · chamada final com cards inclinados dos lados (Veylo: start today)
cta_e = '<div class="hc cf-e" data-r="-9"><div class="hc-t"><span>Integrações</span><em>em sincronia</em></div>' + ''.join('<span class="it">%s%s</span>' % (CHK, t) for t in ['ERP conectado', 'CRM conectado', 'APIs publicadas']) + '</div>'
cta_d = ('<div class="hc cf-d" data-r="9"><div class="hc-t"><span>Entregas no prazo</span><em>+2 p.p.</em></div><div class="gauge g-lg"><div class="g-arc"><svg viewBox="0 0 120 70" aria-hidden="true"><path class="g0" d="M10 60 A50 50 0 0 1 110 60"/><path class="g1" d="M10 60 A50 50 0 0 1 110 60"/></svg><b>97%</b></div></div></div>')
cta = r"""<!-- S14 · CTA final (referência Veylo: start today): título central, cards inclinados dos lados -->
<section class="sec vc" id="contato" aria-labelledby="ctT">
  <div class="vc-luz" aria-hidden="true"></div>
  <div class="wrap">
    <div class="vc-in">
      <div class="vc-lado" aria-hidden="true">""" + cta_e + r"""</div>
      <div class="vc-txt rv">""" + selo('Diagnóstico gratuito') + r"""<h2 class="h2" id="ctT">Quer criar, modernizar ou integrar seu sistema <span class="tone">com segurança e performance?</span></h2>
        <p class="lead">Fale com a equipe da Rumo e descubra como podemos transformar seu desafio em um software que realmente gera valor.</p>
        <div class="vh-acts"><a class="btn btn-primary lg btn-luz" href="mailto:comercial@rumosolucoes.com?subject=Diagn%C3%B3stico%20gratuito%20de%20software">Solicitar um diagnóstico gratuito """ + SETA + r"""</a><a class="btn btn-secondary lg" href="mailto:comercial@rumosolucoes.com?subject=Agendar%20conversa%20sobre%20software">Agendar conversa com um especialista</a></div>
      </div>
      <div class="vc-lado" aria-hidden="true">""" + cta_d + r"""</div>
    </div>
  </div>
</section>

"""

# ------------------------------------------------------------------ 1b · stack que sustentamos (S10b): a mesma faixa da Home, copiada dela (stack_home)
_a = HOME.index('<section class="stack"'); _b = HOME.index('</section>', _a) + len('</section>')
stack = '<!-- S10b · Faixa de tecnologias: a mesma da Home, sem a legenda -->\n' + re.sub(r'\s*<p class="micro cap">.*?</p>', '', HOME[_a:_b], count=1) + '\n\n'
assert 'Stack que sustentamos' not in stack and 'class="marquee"' in stack

# ------------------------------------------------------------------ blocos_ref2 · serviços em grade e processo horizontal (referência do usuário, imagem 12)
I2 = {
 'sis': '<rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/>',
 'leg': '<path d="M21 12a9 9 0 0 0-9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/><path d="M3 12a9 9 0 0 0 9 9 9.75 9.75 0 0 0 6.74-2.74L21 16"/><path d="M16 16h5v5"/>',
 'int': '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/><path d="M12 12V8"/>',
 'app': I['app'],
 'dash': I['graf'],
}
SERV2 = [('sis', 'Sistemas sob medida', 'Construídos para a realidade de cada negócio.'),
         ('leg', 'Remodelagem de sistemas legados', 'Modernizamos plataformas sem perder o que funciona.'),
         ('int', 'Integrações complexas', 'Integramos ERPs, CRMs, APIs, sistemas legados e nuvem.'),
         ('app', 'Aplicativos mobile e web', 'Projetados para performance, segurança e experiência do usuário.'),
         ('dash', 'Painéis e dashboards personalizados', 'Transformamos dados em decisões.')]
cards2 = ''.join('<article class="s2c acende%s"><span class="giro" aria-hidden="true"></span><span class="ict p">%s</span><h3 class="h4">%s</h3><p>%s</p><a class="link" href="#contato">Quero este serviço %s</a></article>'
                 % (' on' if k == 0 else '', svg(I2[c]), t, d, SETA) for k, (c, t, d) in enumerate(SERV2))
cards2 += ('<article class="s2c s2-cta acende"><span class="giro" aria-hidden="true"></span><span class="ict p">' + svg('<path d="M12 5v14"/><path d="M5 12h14"/>') + '</span>'
           '<h3 class="h4">Seu projeto é outro?</h3><p>Conte o desafio e montamos a solução com você.</p><a class="link" href="#contato">Falar com um especialista ' + SETA + '</a></article>')
servicos2 = r"""<!-- S04 · Serviços (referência do usuário): título e botão à esquerda, cards em grade à direita; o card em destaque ganha a borda neon girando -->
<section class="sec s2" id="servicos-sw" aria-labelledby="svT">
  <div class="wrap s2-g">
    <div class="s2-tx rv">
      <h2 class="h3" id="svT">Desenvolvimento completo para cada fase da sua jornada digital.</h2>
      <a class="btn btn-secondary" href="#contato">Quero saber mais """ + SETA + r"""</a>
    </div>
    <div class="s2-grade rv" id="s2Grade">""" + cards2 + r"""</div>
  </div>
</section>

"""
ETAPAS2 = [('Diagnóstico', 'Diagnósticos e mapeamento de necessidades.'), ('MVP', 'Definição técnica e entrega do MVP.'),
           ('Sprints', 'Desenvolvimento ágil com entregas parciais, em sprints.'), ('Go live', 'Testes automatizados, homologação e go live.'),
           ('Evolução', 'Suporte contínuo, integrações futuras e evolução do produto.')]
passos2 = ''.join('<li class="p2"><span class="n">%02d</span><span class="pt" aria-hidden="true"></span><h3 class="h4">%s</h3><p>%s</p></li>' % (k + 1, t, d) for k, (t, d) in enumerate(ETAPAS2))
processo2 = r"""<!-- S05 · Narrativa (referência do usuário): título central e etapas numeradas numa linha horizontal que acende em sequência -->
<section class="sec p2s" id="como-funciona" aria-labelledby="hwT">
  <div class="wrap">
    <div class="p2-cab rv"><h2 class="h3" id="hwT">Como trabalhamos</h2><p>Um processo estruturado, adaptável e com entregas contínuas.</p></div>
    <ol class="p2l rv" id="p2l"><span class="p2-linha" aria-hidden="true"><i id="p2Luz"></i></span>""" + passos2 + r"""</ol>
  </div>
</section>

"""

# ------------------------------------------------------------------ blocos_softdesign · declaração, números, serviços em abas, processo, chamada, clientes, credenciais, por que a Rumo
cab = lambda sel, tit, iid: '<div class="sd-cab rv">' + selo(sel) + '<h2 class="h2" id="%s">%s</h2></div>' % (iid, tit)
sd_dec = r"""<!-- S03 · Declaração (referência SoftDesign): frase grande à esquerda, parágrafo à direita -->
<section class="sec sd-dec" id="declaracao" aria-label="O que fazemos">
  <div class="wrap sd-dec-g">
    <p class="sd-dec-f rv">Do COBOL ao aplicativo: construímos, modernizamos e integramos o software que <span class="ac">move a sua operação.</span></p>
    <p class="sd-dec-p rv">Criamos, remodelamos e conectamos soluções digitais com foco em performance, escalabilidade e experiência, seja no desktop, mobile ou em ambientes críticos.</p>
  </div>
</section>

"""
NUM = [('+70.000', 'Demandas entregues', 'Em operações de missão crítica.'), ('&lt; 2%', 'Taxa de erro', 'Medida sobre as entregas.'),
       ('70+', 'Especialistas em atuação', 'Do mainframe à nuvem.'), ('5.0', 'Nota no Google', 'No perfil da Rumo.')]
sd_num = (r"""<!-- S16 · Números (referência SoftDesign): título central e quatro cards -->
<section class="sec sd-num" id="numeros" aria-labelledby="nmT">
  <div class="wrap">
    """ + cab('Resultados', 'Números que sustentam cada entrega', 'nmT') + r"""
    <div class="sd-num-g">""" + ''.join('<div class="sd-n rv"><b>%s</b><span>%s</span><small>%s</small></div>' % n for n in NUM) + r"""</div>
  </div>
</section>

""")
ABAS = [('Aplicativos', 'Mobile e web', 'Aplicativos para Android e iOS, nativos ou híbridos, e aplicações web projetadas para performance, segurança e experiência do usuário.',
         ['Aplicativos Android e iOS', 'Nativos ou híbridos, com React Native', 'Aplicações web responsivas', 'Integração com os sistemas da empresa']),
        ('Softwares sob medida', 'Sob medida', 'Sistemas web e portais corporativos construídos para a realidade de cada negócio, do desktop ao servidor.',
         ['Sistemas web', 'Portais corporativos', 'Aplicações para ambientes críticos', 'Desktop, Linux e ambientes híbridos']),
        ('Remodelagem de legados', 'Modernização', 'Modernização e refatoração de plataformas, inclusive mainframe e sistemas críticos, sem perder o que funciona.',
         ['Refatoração de código legado', 'COBOL, CICS e DB2', 'Mainframe e sistemas críticos', 'Ambientes em nuvem, com AWS e Azure']),
        ('Integrações e painéis', 'Integração', 'Os seus sistemas conversando entre si e os dados virando decisão.',
         ['ERPs e CRMs', 'Microsserviços e APIs REST e SOAP', 'Sistemas legados e nuvem', 'Painéis e dashboards personalizados'])]
abas_b = ''.join('<button class="sd-tab" type="button" role="tab" id="sdT%d" aria-controls="sdP%d" aria-selected="%s" tabindex="%s">%s</button>'
                 % (k, k, 'true' if k == 0 else 'false', '0' if k == 0 else '-1', t) for k, (t, _, _, _) in enumerate(ABAS))
paineis = ''.join('<div class="sd-pan" role="tabpanel" id="sdP%d" aria-labelledby="sdT%d"%s><div class="sd-pan-l"><span class="sd-tag">%s</span><h3 class="h3">%s</h3><p>%s</p>'
                  '<a class="btn btn-primary sm" href="#contato">Quero este serviço %s</a></div><ul class="sd-pan-r">%s</ul></div>'
                  % (k, k, '' if k == 0 else ' hidden', tg, t, d, SETA, ''.join('<li><i aria-hidden="true"></i>%s</li>' % it for it in its)) for k, (t, tg, d, its) in enumerate(ABAS))
sd_serv = (r"""<!-- S04 · Serviços em abas (referência SoftDesign): quatro abas grandes e um painel com texto à esquerda e entregas à direita -->
<section class="sec sd-serv" id="servicos-sw" aria-labelledby="svT">
  <div class="wrap">
    """ + cab('Serviços', 'Do primeiro aplicativo ao sistema crítico', 'svT') + r"""
    <div class="sd-tabs rv" role="tablist" aria-label="Serviços">""" + abas_b + r"""</div>
    <div class="sd-pans rv">""" + paineis + r"""</div>
  </div>
</section>

""")
ICO_P = ['<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>', '<path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>',
         '<path d="M21 12a9 9 0 1 1-3-6.7L21 8"/><path d="M21 3v5h-5"/>', '<path d="m5 12 5 5L20 7"/>', '<path d="m3 17 6-6 4 4 8-8"/><path d="M14 7h7v7"/>']
PASSOS = [('Diagnóstico', 'Diagnósticos e mapeamento de necessidades.'), ('MVP', 'Definição técnica e entrega do MVP.'),
          ('Sprints', 'Desenvolvimento ágil com entregas parciais, em sprints.'), ('Go live', 'Testes automatizados, homologação e go live.'),
          ('Evolução', 'Suporte contínuo, integrações futuras e evolução do produto.')]
sd_como = (r"""<!-- S05 · Narrativa (referência SoftDesign: lista empilhada num container) -->
<section class="sec sd-como" id="como-funciona" aria-labelledby="hwT">
  <div class="wrap">
    """ + cab('Processo', 'Como trabalhamos', 'hwT') + r"""
    <ol class="sd-lista rv">""" + ''.join('<li><span class="ict p">%s</span><div><span class="n">%02d</span><h3 class="h4">%s</h3><p>%s</p></div></li>' % (svg(ICO_P[k]), k + 1, t, d) for k, (t, d) in enumerate(PASSOS)) + r"""</ol>
  </div>
</section>

""")
sd_faixa = r"""<!-- S14 · Chamada intermediária (referência SoftDesign): faixa com texto e botão -->
<section class="sec sd-fx" aria-labelledby="fxT">
  <div class="wrap">
    <div class="sd-fx-c rv"><div><h2 class="h3" id="fxT">Pronto para tirar o seu projeto do papel?</h2><p>Comece por um diagnóstico gratuito com um especialista da Rumo.</p></div><a class="btn btn-primary btn-luz sm" href="#contato">Agendar uma conversa """ + SETA + r"""</a></div>
  </div>
</section>

"""
CLI9 = [('mercantil', 'Banco Mercantil'), ('santander', 'Santander'), ('bs2', 'Banco BS2'), ('ole-consignado', 'Olé Consignado'), ('mrv', 'MRV Engenharia'),
        ('augusto-cury', 'Augusto Cury'), ('grupo-barigui', 'Grupo Barigui'), ('carbel', 'Carbel'), ('hexagon', 'Hexagon')]
sd_cli = (r"""<!-- S08 · Clientes (referência SoftDesign: grade de logos), só os autorizados (rumo.md 16.3) -->
<section class="sec sd-cli" id="clientes" aria-labelledby="clT">
  <div class="wrap">
    """ + cab('Clientes', 'Empresas que confiam na Rumo', 'clT') + r"""
    <ul class="sd-logos rv">""" + ''.join('<li><img src="../../assets/clientes/%s.png" width="155" height="36" alt="%s" loading="lazy"></li>' % c for c in CLI9) + r"""</ul>
  </div>
</section>

""")
CRED = [('Qualidade', 'ISO 9001:2015', 'Certificação ativa do sistema de gestão da qualidade, pela SAS Certificadora.'),
        ('Pessoas', 'GPTW', 'Entre as melhores empresas para trabalhar em Minas Gerais e no Brasil.'),
        ('Dados', 'LGPD', 'Processos e arquiteturas em conformidade com a Lei Geral de Proteção de Dados.')]
sd_cred = (r"""<!-- S16 · Credenciais (referência SoftDesign: credenciais independentes) -->
<section class="sec sd-cred" id="credenciais" aria-labelledby="crT">
  <div class="wrap">
    """ + cab('Credenciais', 'Credenciais para você decidir com segurança', 'crT') + r"""
    <div class="sd-cred-g">""" + ''.join('<div class="sd-cr rv"><span class="sd-tag">%s</span><b class="h3">%s</b><p>%s</p></div>' % c for c in CRED) + r"""</div>
  </div>
</section>

""")
PQ = [('Do legado ao moderno', 'Da linguagem de mainframe, como COBOL e DB2, à nuvem nativa, a microsserviços e à IA.'),
      ('Corresponsabilidade pela operação', 'Assumimos a estabilidade da operação junto com você, em vez de entregar e sair.'),
      ('Produtos próprios no mercado', 'Concebemos, desenvolvemos e sustentamos produtos como PriceFleet, SGAE e Genial.')]
sd_pq = (r"""<!-- S10 · Diferenciais (referência SoftDesign: lista à esquerda e visual à direita) -->
<section class="sec sd-pq" id="por-que" aria-labelledby="pqT">
  <div class="wrap sd-pq-g">
    <div class="sd-pq-tx">
      <h2 class="h2 rv" id="pqT">Por que escolher a Rumo</h2>
      <ul class="sd-pq-l">""" + ''.join('<li class="rv">%s<div><b class="h4">%s</b><p>%s</p></div></li>' % (svg('<path d="M7 17 17 7"/><path d="M8 7h9v9"/>'), t, d) for t, d in PQ) + r"""</ul>
    </div>
    <div class="sd-pq-vis rv" aria-hidden="true"><div class="sd-pq-a"><span class="sd-tag">Antes</span>""" + cob + r"""</div><div class="sd-pq-b"><span class="sd-tag">Depois</span>""" + linhas_pedido(3) + r"""</div></div>
  </div>
</section>

""")

# ------------------------------------------------------------------ cards_plataformas · iOS, Android, Web e Híbrido
ICO_TP = {
 'ios': '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M10 5h4"/><path d="M11 19h2"/>',
 'android': '<rect x="5" y="9" width="14" height="10" rx="2"/><path d="M8 9a4 4 0 0 1 8 0"/><path d="m8 4 1.5 2.5"/><path d="m16 4-1.5 2.5"/><path d="M10 13h.01"/><path d="M14 13h.01"/>',
 'web': '<circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
 'hib': '<rect x="3" y="4" width="8" height="14" rx="2"/><rect x="13" y="6" width="8" height="14" rx="2"/><path d="M7 15h.01"/><path d="M17 17h.01"/>',
}
TP = [('ios', 'iOS', 'Aplicativos nativos para iPhone', 'Projetados para performance, segurança e experiência do usuário.'),
      ('android', 'Android', 'Aplicativos nativos para Android', 'Integrados aos sistemas que a sua empresa já usa.'),
      ('web', 'Web', 'Aplicações responsivas', 'Portais e sistemas que funcionam em qualquer navegador.'),
      ('hib', 'Híbrido', 'Um código para iOS e Android', 'Aplicativos multiplataforma, com React Native.')]
sd_tp = (r"""<!-- S04 · Plataformas (referência do usuário: cards de número da SoftDesign): ícone, nome grande, subtítulo e texto; borda animada no hover -->
<section class="sec sd-tp" id="plataformas" aria-labelledby="tpT">
  <div class="wrap">
    <h2 class="sr-only" id="tpT">Plataformas para as quais desenvolvemos</h2>
    <div class="tp-g">""" + ''.join('<article class="tp rv" tabindex="0"><span class="giro" aria-hidden="true"></span><div class="tp-h"><span class="ict p">%s</span><b class="tp-n">%s</b></div><h3 class="tp-t">%s</h3><p>%s</p></article>'
                                  % (svg(ICO_TP[k]), n, t, d) for k, n, t, d in TP) + r"""</div>
  </div>
</section>

""")

i = T.index('<main id="top">') + len('<main id="top">'); j = T.index('</main>')
_a = sd_tp.index('<div class="tp-g">'); _b = sd_tp.index('</article></div>') + len('</article></div>')
tp_html = '<div class="wrap rh-tp" role="region" aria-label="Plataformas para as quais desenvolvemos">' + sd_tp[_a:_b] + '</div>'
hero = hero.replace('\n</section>', '\n  ' + tp_html + '\n</section>', 1)
T = T[:i] + '\n\n' + hero + sd_serv + sd_como + sd_faixa + sd_cli + sd_cred + sd_pq + faq2 + cta + T[j:]

# ------------------------------------------------------------------ CSS
css = r"""
/* ================= Softwares e Aplicativos (referência Veylo, no preto da Rumo) ================= */
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.selo{display:inline-flex;align-items:center;gap:8px;height:30px;padding:0 14px;border-radius:var(--radius-pill);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12);background:rgba(255,255,255,.03);font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--fg-muted)}
.selo::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--brand)}
.cab-c{display:flex;flex-direction:column;align-items:center;gap:18px;max-width:820px;margin:0 auto 64px;text-align:center}
.cd-pt{background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950))}
.kp{display:flex;flex-direction:column;gap:2px;padding:12px 14px;border-radius:var(--radius-md);background:rgba(255,255,255,.04)}
.kp span{font-size:var(--text-caption);color:var(--fg-muted)}
.kp b{font-size:var(--text-h4);font-weight:500}
.kp em{font-style:normal;font-size:var(--text-caption);color:var(--color-neon-green)}
.m-btn{display:inline-flex;align-items:center;justify-content:center;height:30px;padding:0 14px;border-radius:var(--radius-pill);background:var(--brand);color:var(--on-brand);font-size:var(--text-caption);font-weight:500}
.m-bar{display:flex;align-items:center;gap:6px;height:32px;padding:0 12px;box-shadow:inset 0 -1px 0 rgba(255,255,255,.06)}
.m-bar i{width:8px;height:8px;border-radius:50%;background:rgba(255,255,255,.14)}
.m-bar span{margin-left:8px;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-family:var(--font-mono);font-size:var(--text-mono-micro);color:var(--fg-subtle)}
.sk-h{display:block;height:30px;border-radius:var(--radius-md);background:rgba(0,172,229,.18)}
.sk-g{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.sk-g span,.sk-c{display:block;height:58px;border-radius:var(--radius-md);background:rgba(255,255,255,.05)}
.sk{display:block;height:7px;border-radius:var(--radius-pill);background:rgba(255,255,255,.12)}
.sk.w8{width:80%}.sk.w5{width:50%}
.sw{position:relative;flex:none;width:32px;height:18px;border-radius:var(--radius-pill);background:rgba(255,255,255,.12);transition:background-color var(--dur-base)}
.sw i{position:absolute;top:3px;left:3px;width:12px;height:12px;border-radius:50%;background:var(--fg-muted);transition:transform var(--dur-base) var(--ease-out),background-color var(--dur-base)}
.sw.on{background:var(--brand)}
.sw.on i{transform:translateX(14px);background:var(--on-brand)}
.cob{margin:0;padding:14px;border-radius:var(--radius-md);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.06);font-family:var(--font-mono);font-size:var(--text-mono-micro);line-height:1.9;color:var(--fg-subtle);white-space:pre;overflow:hidden}
.pd{display:grid;grid-template-columns:28px minmax(0,1fr) auto auto;align-items:center;gap:10px;height:44px;padding:0 10px;border-radius:var(--radius-md);background:rgba(255,255,255,.03)}
.pd .av{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:rgba(0,172,229,.16);color:var(--color-light-near);font-size:var(--text-mono-micro);font-weight:600}
.pd b{font-weight:500;font-size:var(--text-small);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pd .vl{font-size:var(--text-caption);color:var(--fg-muted)}
.pd em{font-style:normal;font-size:var(--text-mono-micro);padding:3px 10px;border-radius:var(--radius-pill)}
em.ok{background:rgba(61,220,151,.14);color:var(--color-neon-green)}
em.and{background:rgba(0,172,229,.14);color:var(--color-light-near)}
em.pen{background:rgba(155,140,255,.14);color:var(--color-neon-violet)}
.brs{display:flex;align-items:flex-end;gap:8px;height:110px}
.brs i{flex:1;border-radius:var(--radius-xs) var(--radius-xs) 0 0;background:linear-gradient(180deg,var(--color-light-near),var(--brand) 40%,var(--color-rumo-700));transform-origin:bottom;transition:transform var(--dur-slow) var(--ease-out)}
.gauge{display:flex;flex-direction:column;align-items:center;gap:4px}
.gauge > span{font-size:var(--text-caption);color:var(--fg-muted)}
.g-arc{position:relative;width:100%;max-width:140px}
.g-lg .g-arc{max-width:200px}
.gauge svg{display:block;width:100%;fill:none;stroke-width:10;stroke-linecap:round}
.gauge .g0{stroke:rgba(255,255,255,.08)}
.gauge .g1{stroke:var(--brand);stroke-dasharray:157;stroke-dashoffset:5;transition:stroke-dashoffset var(--dur-cinematic) var(--ease-out)}
.g-arc b{position:absolute;left:0;right:0;bottom:0;text-align:center;font-size:var(--text-h4);font-weight:500}

/* 1 · hero */
.vh{position:relative;padding:calc(var(--section-y) + 64px) 0 0;overflow:hidden}
.vh-luz{position:absolute;left:50%;top:-30%;width:1400px;height:900px;transform:translateX(-50%);background:radial-gradient(50% 50% at 50% 50%,rgba(0,172,229,.28),rgba(0,90,120,.12) 45%,rgba(0,172,229,0) 70%);pointer-events:none}
.vh::after{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.08) 1px,transparent 1.2px);background-size:28px 28px;-webkit-mask-image:radial-gradient(60% 50% at 50% 30%,#000,transparent);mask-image:radial-gradient(60% 50% at 50% 30%,#000,transparent);pointer-events:none}
.vh .wrap{position:relative;z-index:1}
.vh-txt{display:flex;flex-direction:column;align-items:center;gap:24px;max-width:980px;margin:0 auto;text-align:center}
.vh-h1{text-wrap:balance}
.vh-txt .lead{max-width:640px;color:var(--fg-muted)}
.vh-acts{display:flex;justify-content:center;flex-wrap:wrap;gap:12px;margin-top:8px}
.vh-palco{position:relative;display:grid;grid-template-columns:1fr 1.25fr 1fr;align-items:end;gap:28px;max-width:1120px;margin:72px auto 0;padding-bottom:40px;perspective:1400px}
.vh-palco::after{content:"";position:absolute;left:-10%;right:-10%;bottom:0;height:45%;background:linear-gradient(180deg,rgba(5,5,5,0),var(--bg));pointer-events:none}
.hc{display:flex;flex-direction:column;gap:12px;padding:20px;border-radius:var(--radius-panel);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 1px 0 rgba(255,255,255,.08),0 40px 80px -30px rgba(0,0,0,.9),0 0 0 1px rgba(255,255,255,.04);transition:transform var(--dur-slow) var(--ease-out),opacity var(--dur-slow) var(--ease-out)}
.hc-t{display:flex;justify-content:space-between;align-items:center;gap:10px}
.hc-t span{font-weight:500;font-size:var(--text-small)}
.hc-t em{font-style:normal;font-size:var(--text-mono-micro);color:var(--color-neon-green)}
.hc-t em.vivo{color:var(--color-light-near);display:inline-flex;align-items:center;gap:6px}
.hc-t em.vivo::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--brand)}
.hc-ok{display:flex;align-items:center;gap:8px;font-size:var(--text-caption);color:var(--color-neon-green)}
.hc-ok .ico{width:16px;height:16px}
.hc-n{font-size:var(--text-h3);font-weight:500}
.hc-e{transform:translateY(36px) rotate(-8deg)}
.hc-d{transform:translateY(36px) rotate(8deg)}
.hc-m{transform:translateY(0)}
.hc-m .pd{background:rgba(255,255,255,.04)}

/* 2 · tela do sistema */
.vt{padding-top:24px}
.vt-painel{padding:48px 48px 0;border-radius:var(--radius-panel);background:radial-gradient(70% 80% at 50% 0%,rgba(0,172,229,.26),rgba(0,90,120,.1) 50%,rgba(0,172,229,0) 75%),linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));overflow:hidden;perspective:1600px}
.vt-jan{display:grid;grid-template-columns:220px minmax(0,1fr);min-height:560px;border-radius:var(--radius-lg) var(--radius-lg) 0 0;background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08),0 -20px 60px -20px rgba(0,172,229,.35);transform-origin:50% 0;transition:transform var(--dur-instant) linear}
.vt-menu{display:flex;flex-direction:column;gap:4px;padding:20px 14px;box-shadow:inset -1px 0 0 rgba(255,255,255,.06)}
.vt-menu .marca{display:flex;align-items:center;gap:10px;margin-bottom:18px;padding:0 8px;font-weight:600}
.vt-menu .marca i{width:24px;height:24px;border-radius:var(--radius-sm);background:linear-gradient(135deg,var(--color-light-near),var(--brand))}
.vt-menu > span:not(.marca){display:flex;align-items:center;gap:10px;height:38px;padding:0 10px;border-radius:var(--radius-md);color:var(--fg-muted);font-size:var(--text-small)}
.vt-menu > span .ico{width:18px;height:18px}
.vt-menu > span.on{background:rgba(0,172,229,.12);color:var(--fg)}
.vt-menu > span.on .ico{color:var(--brand)}
.vt-main{display:flex;flex-direction:column;gap:18px;padding:20px 24px 28px;min-width:0}
.vt-top{display:flex;align-items:center;gap:16px}
.vt-top b{font-size:var(--text-h4);font-weight:500;margin-right:auto}
.vt-top .busca{display:flex;align-items:center;gap:10px;height:36px;width:320px;padding:0 14px;border-radius:var(--radius-pill);background:rgba(255,255,255,.04);color:var(--fg-subtle);font-size:var(--text-caption)}
.vt-top .busca .ico,.vt-top .ico-s .ico{width:16px;height:16px}
.vt-top .ico-s{color:var(--fg-muted);display:grid}
.vt-top .eu{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:rgba(0,172,229,.18);color:var(--color-light-near);font-size:var(--text-mono-micro);font-weight:600}
.vt-kpis{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.vt-kpis .kp{padding:16px 18px;background:rgba(255,255,255,.035)}
.vt-grid{display:grid;grid-template-columns:1.4fr 1fr;gap:14px;flex:1}
.vt-c{display:flex;flex-direction:column;gap:10px;padding:16px;border-radius:var(--radius-lg);background:rgba(255,255,255,.025)}
.vt-ct{display:flex;justify-content:space-between;align-items:center}
.vt-ct span{font-size:var(--text-small);font-weight:500}
.vt-ct em{font-style:normal;font-size:var(--text-mono-micro);color:var(--fg-subtle)}
.area{width:100%;height:190px;color:var(--brand)}
.area .ln{stroke-dasharray:900;stroke-dashoffset:900;transition:stroke-dashoffset var(--dur-cinematic) var(--ease-out)}
.vis .area .ln,.vt-painel.in .area .ln{stroke-dashoffset:0}
.vt-plat{list-style:none;margin:56px 0 0;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:24px}
.vt-plat li{display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}
.vt-plat b{font-weight:500}
.vt-plat span:not(.ict){color:var(--fg-muted);font-size:var(--text-small)}

/* 3 · bento */
.bento{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:20px}
.bt{grid-column:span 2;display:flex;flex-direction:column;border-radius:var(--radius-panel);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 1px 0 rgba(255,255,255,.06);overflow:hidden;transition:transform var(--dur-base) var(--ease-out)}
.bt.l{grid-column:span 3}
.bt:hover{transform:translateY(-4px)}
.bt-tx{display:flex;flex-direction:column;gap:8px;padding:0 28px 28px}
.bt-tx p{color:var(--fg-muted);font-size:var(--text-small)}
.il{position:relative;height:280px;margin:12px 12px 24px;border-radius:var(--radius-lg);background:radial-gradient(70% 70% at 50% 30%,rgba(0,172,229,.12),rgba(0,172,229,0) 70%);display:flex;align-items:center;justify-content:center;overflow:hidden}
.il-sis .fm{width:78%;display:flex;flex-direction:column;gap:8px;padding:18px;border-radius:var(--radius-lg);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)}
.il-sis .lb{font-size:var(--text-mono-micro);color:var(--fg-subtle);text-transform:uppercase;font-family:var(--font-mono)}
.il-sis .in{display:flex;align-items:center;height:34px;padding:0 12px;border-radius:var(--radius-sm);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);font-size:var(--text-small)}
.il-sis .in i{font-style:normal}
.il-sis .in i.esc{box-shadow:1px 0 0 var(--brand)}
.il-sis .tg{display:flex;align-items:center;gap:10px;margin:4px 0;font-size:var(--text-caption);color:var(--fg-muted)}
.il-sis .m-btn{align-self:flex-start}
.il-leg{gap:12px;padding:0 16px}
.il-leg .lg-a{flex:1;min-width:0}
.il-leg .lg-s{flex:none;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:var(--brand);color:var(--on-brand)}
.il-leg .lg-s .ico{width:18px;height:18px}
.il-leg .lg-b{flex:1;display:flex;flex-direction:column;gap:8px;padding:12px;border-radius:var(--radius-md);background:radial-gradient(90% 70% at 50% 0%,rgba(0,172,229,.16),rgba(0,172,229,0) 70%),var(--color-ink-925);box-shadow:inset 0 0 0 1px rgba(0,172,229,.35);opacity:.3;transform:translateX(-10px);transition:opacity var(--dur-slow) var(--ease-out),transform var(--dur-slow) var(--ease-out)}
.vis .il-leg .lg-b{opacity:1;transform:none}
.hub{width:100%;height:100%}
.hub .fio{fill:none;stroke:rgba(0,172,229,.55);stroke-width:1.5;stroke-dasharray:5 7}
.bt:hover .hub .fio{animation:flui var(--dur-cinematic) linear infinite}
.hub .no rect{fill:var(--color-ink-950);stroke:rgba(255,255,255,.14)}
.hub .no text{fill:var(--fg-muted);font-family:var(--font-sans);font-size:var(--text-caption);text-anchor:middle}
.hub .cen rect{fill:var(--color-ink-925);stroke:var(--brand)}
.hub .cen text{fill:var(--fg);font-weight:500}
@keyframes flui{to{stroke-dashoffset:-24}}
.il-app{align-items:flex-end;gap:16px;padding:24px 24px 0}
.ap-web{flex:1;min-width:0;height:88%;border-radius:var(--radius-lg) var(--radius-lg) 0 0;background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)}
.ap-wc{display:flex;flex-direction:column;gap:10px;padding:16px}
.ap-fone{flex:none;width:150px;height:100%;padding:8px 8px 0;border-radius:var(--radius-panel) var(--radius-panel) 0 0;background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14);transform:translateY(24px);transition:transform var(--dur-slow) var(--ease-out)}
.vis .ap-fone{transform:none}
.ap-fc{height:100%;display:flex;flex-direction:column;gap:9px;padding:14px 10px;border-radius:var(--radius-lg) var(--radius-lg) 0 0;background:var(--color-ink-925)}
.ap-fc .m-btn{margin-top:auto;margin-bottom:12px}
.il-dash{flex-direction:column;align-items:stretch;justify-content:center;gap:14px;padding:0 24px}
.ds-k{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.ds-g{display:grid;grid-template-columns:140px minmax(0,1fr);align-items:end;gap:18px}
.il .brs i,.hc .brs i{transform:scaleY(.08)}
.vis .il .brs i,.vh .hc .brs i{transform:scaleY(1)}
.vis .il .brs i:nth-child(2),.vh .brs i:nth-child(2){transition-delay:var(--dur-instant)}.vis .il .brs i:nth-child(3),.vh .brs i:nth-child(3){transition-delay:var(--dur-fast)}
.vis .il .brs i:nth-child(4),.vh .brs i:nth-child(4){transition-delay:calc(var(--dur-fast) + var(--dur-instant))}.vis .il .brs i:nth-child(5),.vh .brs i:nth-child(5){transition-delay:var(--dur-base)}
.vis .il .brs i:nth-child(6),.vh .brs i:nth-child(6){transition-delay:calc(var(--dur-base) + var(--dur-instant))}.vis .il .brs i:nth-child(n+7),.vh .brs i:nth-child(n+7){transition-delay:calc(var(--dur-base) + var(--dur-fast))}
.gauge .g1{stroke-dashoffset:157}
.vis .gauge .g1,.vc.vis .gauge .g1{stroke-dashoffset:5}
.nota-c{margin-top:28px;text-align:center;font-size:var(--text-caption);color:var(--fg-subtle)}
.nota-c .link{font-size:var(--text-small)}

/* 4 · tecnologias */
.vi{overflow:hidden}
.vi-palco{position:relative;min-height:640px;display:flex;align-items:center;justify-content:center}
.vi-palco::before{content:"";position:absolute;left:50%;top:50%;width:760px;height:520px;transform:translate(-50%,-50%);background:radial-gradient(50% 50% at 50% 50%,rgba(0,172,229,.16),rgba(0,172,229,0) 70%);pointer-events:none}
.vi-tiles{position:absolute;inset:0}
.tl{position:absolute;display:flex;flex-direction:column;align-items:center;gap:8px;transform:translate(-50%,-50%);transition:opacity var(--dur-base) var(--ease-out),transform var(--dur-base) var(--ease-out),filter var(--dur-base)}
.tl svg{width:64px;height:64px;padding:16px;border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 1px 0 rgba(255,255,255,.08),0 20px 40px -20px rgba(0,0,0,.9);fill:currentColor;color:var(--fg-muted);transition:box-shadow var(--dur-base) var(--ease-out)}
.tl svg.gl{fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.tl small{font-family:var(--font-mono);font-size:var(--text-mono-micro);color:var(--fg-subtle);white-space:nowrap}
.vi-palco.foco .tl.on svg{color:var(--fg)}
.vi-palco.foco .tl{opacity:.18;filter:grayscale(1)}
.vi-palco.foco .tl.on{opacity:1;filter:none}
.vi-palco.foco .tl.on svg{box-shadow:inset 0 0 0 1px rgba(0,172,229,.7),0 0 36px -8px rgba(0,172,229,.7)}
.vi-txt{position:relative;z-index:1;display:flex;flex-direction:column;align-items:center;gap:20px;max-width:640px;text-align:center}
.vi-chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:8px}
.ch{height:34px;padding:0 14px;border:0;border-radius:var(--radius-pill);background:rgba(255,255,255,.04);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);color:var(--fg-muted);font:inherit;font-size:var(--text-small);cursor:pointer;transition:background-color var(--dur-fast),color var(--dur-fast),box-shadow var(--dur-fast)}
.ch:hover,.ch.on{color:var(--fg);background:rgba(0,172,229,.12);box-shadow:inset 0 0 0 1px rgba(0,172,229,.6)}
.ch:focus-visible{outline:0;box-shadow:0 0 0 3px rgba(0,172,229,.45)}
.vi-desc{min-height:3em;color:var(--fg-subtle);font-size:var(--text-small)}

/* 5 · processo */
.vps{position:relative;list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:96px}
.vps-linha{position:absolute;left:50%;top:0;bottom:0;width:2px;transform:translateX(-50%);border-radius:var(--radius-xs);background:rgba(255,255,255,.08)}
.vps-linha i{position:absolute;inset:0;transform-origin:top;transform:scaleY(0);background:linear-gradient(180deg,var(--color-light-near),var(--brand) 40%,var(--color-rumo-700))}
.vp{position:relative;display:grid;grid-template-columns:minmax(0,1fr) 120px minmax(0,1fr);align-items:center}
.vp-tx{grid-column:1;grid-row:1;display:flex;flex-direction:column;gap:12px;max-width:440px;justify-self:end;text-align:left}
.vp-tx .n{font-family:var(--font-mono);font-size:var(--text-label);color:var(--brand-text)}
.vp-tx p{color:var(--fg-muted)}
.vp-no{grid-column:2;grid-row:1;justify-self:center;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14);font-family:var(--font-mono);font-size:var(--text-small);color:var(--fg-muted);z-index:1;transition:background-color var(--dur-base),color var(--dur-base),box-shadow var(--dur-base)}
.vp.on .vp-no{background:var(--brand);color:var(--on-brand);box-shadow:0 0 0 6px rgba(0,172,229,.14),0 0 28px -6px rgba(0,172,229,.8)}
.vp-vis{grid-column:3;grid-row:1;justify-self:start;width:100%;max-width:440px}
.vp.inv .vp-tx{grid-column:3;justify-self:start}
.vp.inv .vp-vis{grid-column:1;justify-self:end}
.pv{position:relative;display:flex;flex-direction:column;gap:10px;padding:22px;border-radius:var(--radius-panel);background:radial-gradient(80% 80% at 50% 0%,rgba(0,172,229,.14),rgba(0,172,229,0) 70%),linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)}
.pv-t{font-weight:500;font-size:var(--text-small);margin-bottom:4px}
.pv .it{display:flex;align-items:center;gap:10px;min-height:40px;padding:0 12px;border-radius:var(--radius-md);background:rgba(255,255,255,.035);font-size:var(--text-small)}
.pv .it .ico{width:16px;height:16px;color:var(--color-neon-green)}
.pv .it em{margin-left:auto;font-style:normal;font-size:var(--text-mono-micro);color:var(--fg-subtle)}
.pv-tog .it{justify-content:space-between}
.pv-spr .it b{font-weight:500;width:64px;flex:none}
.pv-spr .br{flex:1;height:6px;border-radius:var(--radius-pill);background:rgba(255,255,255,.08);overflow:hidden}
.pv-spr .br i{display:block;height:100%;border-radius:inherit;background:var(--brand)}
.pv-spr .it em{width:84px;text-align:right}
.pv-ev svg{width:100%;height:110px;color:var(--brand)}
.pv-tag{position:absolute;right:22px;top:52px;display:inline-flex;align-items:center;gap:6px;padding:4px 10px;border-radius:var(--radius-pill);background:rgba(0,172,229,.16);color:var(--color-light-near);font-size:var(--text-mono-micro)}
.pv-tag .ico{width:12px;height:12px}

/* 6 · chamada final */
.vc{position:relative;overflow:hidden}
.vc-luz{position:absolute;left:50%;top:50%;width:1100px;height:700px;transform:translate(-50%,-50%);background:radial-gradient(50% 50% at 50% 50%,rgba(0,172,229,.2),rgba(0,90,120,.08) 45%,rgba(0,172,229,0) 70%);pointer-events:none}
.vc-in{position:relative;display:grid;grid-template-columns:1fr 2fr 1fr;align-items:center;gap:32px}
.vc-txt{display:flex;flex-direction:column;align-items:center;gap:22px;text-align:center}
.vc-txt .lead{max-width:620px;color:var(--fg-muted)}
.vc-lado .hc{max-width:280px}
.cf-e{transform:rotate(-9deg);justify-self:end}
.cf-d{transform:rotate(9deg)}
.vc-lado .it{display:flex;align-items:center;gap:10px;height:36px;padding:0 12px;border-radius:var(--radius-md);background:rgba(255,255,255,.035);font-size:var(--text-small)}
.vc-lado .it .ico{width:16px;height:16px;color:var(--color-neon-green)}

/* serviços (referência do usuário): texto à esquerda, cards à direita */
.s2-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:start}
.s2-tx{grid-column:1/5;display:flex;flex-direction:column;align-items:flex-start;gap:28px;padding-top:8px}
.s2-tx .h3{max-width:400px}
.s2-grade{grid-column:6/13;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.s2c{position:relative;isolation:isolate;display:flex;flex-direction:column;align-items:flex-start;gap:12px;min-height:250px;padding:28px;border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 1px 0 rgba(255,255,255,.06);transition:transform var(--dur-base) var(--ease-out),box-shadow var(--dur-base) var(--ease-out)}
.s2c > *:not(.giro){position:relative;z-index:1}
.s2c .giro::after{background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950))}
.s2c .ict{margin-bottom:12px}
.s2c p{color:var(--fg-muted);font-size:var(--text-small)}
.s2c .link{margin-top:auto;font-size:var(--text-small)}
.s2c.on{transform:rotate(-2deg) translateY(-6px);box-shadow:0 30px 60px -30px rgba(0,172,229,.5)}
.s2c.on .giro{opacity:1}
.s2c.on .ict{background:var(--brand);color:var(--on-brand);box-shadow:0 0 0 6px rgba(0,172,229,.12),0 0 28px -6px rgba(0,172,229,.7)}
.s2-cta{background:none;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)}

/* processo (referência do usuário): números grandes, ponto na linha, título e texto */
.p2-cab{display:flex;flex-direction:column;align-items:center;gap:12px;margin-bottom:72px;text-align:center}
.p2-cab p{color:var(--fg-muted)}
.p2l{position:relative;list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:24px}
.p2-linha{position:absolute;left:10%;right:10%;top:calc(var(--text-display) * 1.15 + 26px);height:1px;background:rgba(255,255,255,.14)}
.p2-linha i{position:absolute;inset:0;transform-origin:left;transform:scaleX(0);background:linear-gradient(90deg,var(--color-rumo-700),var(--brand),var(--color-light-near));transition:transform var(--dur-cinematic) var(--ease-out)}
.p2{display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}
.p2 .n{font-size:var(--text-display);line-height:1.15;font-weight:500;letter-spacing:var(--text-display--letter-spacing);color:var(--fg-subtle);transition:color var(--dur-slow) var(--ease-out)}
.p2 .pt{position:relative;z-index:1;width:12px;height:12px;margin:10px 0 18px;border-radius:50%;background:var(--color-ink-950);box-shadow:inset 0 0 0 2px rgba(255,255,255,.3);transition:background-color var(--dur-base),box-shadow var(--dur-base)}
.p2 p{color:var(--fg-muted);font-size:var(--text-small);max-width:220px}
.p2.on .n{color:var(--fg)}
.p2.on .pt{background:var(--brand);box-shadow:0 0 0 5px rgba(0,172,229,.16),0 0 18px -2px rgba(0,172,229,.8)}

@media (max-width:960px){
  .s2-tx,.s2-grade{grid-column:1/-1}.s2-g{row-gap:40px}
  .p2l{grid-template-columns:1fr;gap:36px}.p2-linha{display:none}
  .p2{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:20px;row-gap:6px;align-items:baseline;text-align:left}
  .p2 .n{grid-row:1/4;font-size:var(--text-h1)}.p2 .pt{display:none}
}
@media (max-width:640px){.s2-grade{grid-template-columns:1fr}.s2c{min-height:0}.s2c.on{transform:none}}

/* hero: clientes abaixo dos botões */
.rh-cli{display:flex;flex-direction:column;gap:14px;width:100%;margin-top:16px;padding-top:24px;border-top:1px solid var(--border)}
.rh-cli > span{font-family:var(--font-mono);font-size:var(--text-mono-micro);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--fg-subtle)}
.rh-logos{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px 24px;align-items:center}
.rh-logos img{width:100%;max-width:140px;height:auto;filter:brightness(0) invert(1);opacity:.5;transition:opacity var(--dur-fast)}
.rh-logos img:hover{opacity:.9}

/* necessidade: barra de abas fixa e etapas */
.nec{position:relative;padding-bottom:var(--section-y)}
.nec-bar{position:sticky;top:72px;z-index:20;background:rgba(5,5,5,.82);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);box-shadow:inset 0 -1px 0 var(--border)}
.nec-bar .wrap{display:flex;justify-content:space-between;align-items:center;gap:24px;min-height:72px}
.nec-bar h2{font-size:var(--text-body);font-weight:500;color:var(--fg-muted)}
.nec-bar nav{display:flex;gap:8px}
.nec-bar nav a{display:inline-flex;align-items:center;height:38px;padding:0 18px;border-radius:var(--radius-pill);box-shadow:inset 0 0 0 1px var(--border-strong);color:var(--fg-muted);font-size:var(--text-small);transition:background-color var(--dur-fast),color var(--dur-fast),box-shadow var(--dur-fast)}
.nec-bar nav a:hover{color:var(--fg)}
.nec-bar nav a.on{background:var(--fg);color:var(--bg);box-shadow:none}
.ne{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:start;padding-top:96px;scroll-margin-top:144px}
.ne-l{grid-column:1/5;position:sticky;top:184px;display:flex;flex-direction:column;align-items:flex-start;gap:18px}
.ne-l p{color:var(--fg-muted)}
.ne-l .btn{margin-top:8px}
.ne-r{grid-column:6/13;display:flex;flex-direction:column;gap:16px}
.nc{display:flex;flex-direction:column;align-items:flex-start;gap:14px;padding:32px;border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)}
.nc-tags{display:flex;flex-wrap:wrap;gap:8px}
.nc-tags span{padding:4px 10px;border-radius:var(--radius-pill);font-family:var(--font-mono);font-size:var(--text-mono-micro);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--color-light-near);background:rgba(0,172,229,.12)}
.nc-tags span + span{color:var(--color-neon-green);background:rgba(61,220,151,.12)}
.nc p{color:var(--fg-muted);max-width:560px}
.nc details{width:100%}
.nc summary{display:inline-flex;align-items:center;gap:8px;list-style:none;cursor:pointer;font-size:var(--text-small);color:var(--brand-text)}
.nc summary::-webkit-details-marker{display:none}
.nc summary .ico{width:16px;height:16px;transition:transform var(--dur-fast) var(--ease-out)}
.nc details[open] summary .ico{transform:rotate(180deg)}
.nc ul{list-style:none;margin:18px 0 0;padding:18px 0 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 24px;border-top:1px solid var(--border)}
.nc li{display:flex;align-items:flex-start;gap:10px;font-size:var(--text-small);color:var(--fg)}
.nc li .ico{flex:none;width:16px;height:16px;margin-top:3px;color:var(--color-neon-green)}

/* pontes para outras frentes */
.pt-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:stretch}
.pt-tx{grid-column:1/5;display:flex;flex-direction:column;gap:16px}
.pt-tx p{color:var(--fg-muted)}
.pt-c{grid-column:span 4;display:flex;flex-direction:column;gap:14px;padding:32px;border-radius:var(--radius-lg);box-shadow:inset 0 0 0 1px var(--border);transition:box-shadow var(--dur-base) var(--ease-out),transform var(--dur-base) var(--ease-out)}
.pt-c:nth-of-type(1){grid-column:5/9}.pt-c:nth-of-type(2){grid-column:9/13}
.pt-c .micro{color:var(--brand-text)}
.pt-c > span:not(.micro):not(.link){color:var(--fg-muted);font-size:var(--text-small)}
.pt-c .link{margin-top:auto}
.pt-c:hover{box-shadow:inset 0 0 0 1px rgba(0,172,229,.55);transform:translateY(-3px)}

/* modelos de contratação */
.md-cab{display:flex;flex-direction:column;gap:16px;max-width:820px;margin-bottom:56px}
.md-cab p{color:var(--fg-muted);max-width:640px}
.md-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.md-c{display:flex;flex-direction:column;align-items:flex-start;gap:14px;min-height:300px;padding:32px;border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)}
.md-c .n{font-family:var(--font-mono);font-size:var(--text-label);color:var(--brand-text)}
.md-c p{color:var(--fg-muted);font-size:var(--text-small)}
.md-c .link{margin-top:auto;font-size:var(--text-small)}

/* tecnologias em grade */
.tg-cab{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:end;margin-bottom:48px}
.tg-cab .h2{grid-column:1/7}.tg-cab p{grid-column:8/13;color:var(--fg-muted)}
.tg{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));border-radius:var(--radius-lg);box-shadow:inset 0 0 0 1px var(--border);overflow:hidden}
.tg li{display:flex;align-items:center;justify-content:center;gap:12px;height:96px;padding:0 12px;box-shadow:inset -1px -1px 0 var(--border);color:var(--fg-subtle);transition:color var(--dur-fast)}
.tg li:hover{color:var(--fg)}
.tg svg{flex:none;width:26px;height:26px;fill:currentColor}
.tg svg.gl{fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.tg span{font-size:var(--text-small);font-weight:500;white-space:nowrap}

@media (max-width:960px){
  .nec-bar .wrap{flex-direction:column;align-items:flex-start;gap:10px;padding-block:12px}.nec-bar nav{overflow-x:auto;max-width:100%}
  .ne{padding-top:64px}.ne-l,.ne-r{grid-column:1/-1}.ne-l{position:static;margin-bottom:28px}
  .pt-tx,.pt-c:nth-of-type(1),.pt-c:nth-of-type(2){grid-column:1/-1}.pt-g{row-gap:16px}
  .md-g{grid-template-columns:1fr}.md-c{min-height:0}
  .tg-cab .h2,.tg-cab p{grid-column:1/-1}.tg-cab{row-gap:12px}.tg{grid-template-columns:repeat(3,minmax(0,1fr))}
}
@media (max-width:640px){.nc{padding:24px}.nc ul{grid-template-columns:1fr}.tg{grid-template-columns:repeat(2,minmax(0,1fr))}.rh-logos{grid-template-columns:repeat(3,minmax(0,1fr))}}

/* 1b · stack que sustentamos: igual à Home (S10b) */
.stack{position:relative;padding-block:var(--section-y-tight)}
.stack .cap{text-align:center;color:var(--fg-subtle);margin:0}
.stack .marquee{margin-top:28px;border-radius:var(--radius-lg);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08),0 24px 48px -24px rgba(5,5,5,.9);-webkit-mask-image:none;mask-image:none}
.stack .marquee::before,.stack .marquee::after{content:"";position:absolute;top:0;bottom:0;width:120px;z-index:1;pointer-events:none}
.stack .marquee::before{left:0;background:linear-gradient(90deg,var(--color-ink-950),rgba(5,5,5,0));border-radius:var(--radius-lg) 0 0 var(--radius-lg)}
.stack .marquee::after{right:0;background:linear-gradient(270deg,var(--color-ink-950),rgba(5,5,5,0));border-radius:0 var(--radius-lg) var(--radius-lg) 0}
.stack .track .set{gap:0;padding-right:0}
.stack .tech{height:88px;padding:0 44px;box-shadow:inset -1px 0 0 rgba(255,255,255,.1)}
.stack .tech .gl{fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.tech.t-java svg{color:var(--logo-java)}.tech.t-dotnet svg{color:var(--logo-dotnet)}.tech.t-python svg{color:var(--logo-python)}.tech.t-javascript svg{color:var(--logo-javascript)}
.tech.t-php svg{color:var(--logo-php)}.tech.t-angular svg{color:var(--logo-angular)}.tech.t-react svg{color:var(--logo-react)}.tech.t-oracle svg{color:var(--logo-oracle)}
.tech.t-mysql svg{color:var(--logo-mysql)}.tech.t-mongodb svg{color:var(--logo-mongodb)}.tech.t-postgresql svg{color:var(--logo-postgresql)}.tech.t-aws svg{color:var(--logo-aws)}
.tech.t-googlecloud svg{color:var(--logo-googlecloud)}.tech.t-docker svg{color:var(--logo-docker)}.tech.t-kubernetes svg{color:var(--logo-kubernetes)}.tech.t-n8n svg{color:var(--logo-n8n)}
.tech.t-claude svg{color:var(--logo-claude)}.tech.t-gemini svg{color:var(--logo-gemini)}.tech.t-redis svg{color:var(--logo-redis)}

/* 1 · hero (referência wild-hours, espelhada): foto à esquerda, texto à direita */
.rh{position:relative;min-height:max(800px,100vh);display:flex;align-items:center;padding:140px 0 72px;overflow:hidden}
.rh-foto{position:absolute;left:0;top:0;bottom:0;width:72%}
.rh-foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:0 40%}
.rh-foto::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(5,5,5,0) 42%,rgba(5,5,5,.55) 70%,var(--bg) 100%),linear-gradient(180deg,rgba(5,5,5,.55) 0%,rgba(5,5,5,0) 22%,rgba(5,5,5,0) 70%,var(--bg) 100%)}
.rh-cod{position:absolute;inset:0;margin:0;padding:96px 0 0 32px;overflow:hidden;font-family:var(--font-mono);font-size:var(--text-mono-micro);line-height:1.75;white-space:pre;color:var(--color-light-near);background:rgba(5,5,5,.6);opacity:0;-webkit-mask-image:radial-gradient(circle 200px at var(--mx) var(--my),#000 0%,rgba(0,0,0,.55) 45%,transparent 72%);mask-image:radial-gradient(circle 200px at var(--mx) var(--my),#000 0%,rgba(0,0,0,.55) 45%,transparent 72%);transition:opacity var(--dur-base) var(--ease-out);pointer-events:none;z-index:1}
.rh-cod.on{opacity:1}
.rh-dica{position:absolute;left:max(24px,calc((100vw - 1440px) / 2 + 80px));bottom:32px;z-index:2;font-family:var(--font-mono);font-size:var(--text-mono-micro);color:var(--fg-subtle)}
.rh .wrap{position:relative;z-index:2;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;pointer-events:none}
.rh-tx{grid-column:6/13;justify-self:end;width:max-content;max-width:100%;display:flex;flex-direction:column;align-items:flex-start;gap:24px;pointer-events:auto}
.rh-olho{font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--fg-muted)}
.rh-olho i{font-style:normal;color:var(--brand)}
.rh-h1{font-size:var(--text-h1);line-height:var(--text-h1--line-height);letter-spacing:var(--text-h1--letter-spacing)}
.rh-h1 .ln{display:block;white-space:nowrap}
.rh-h1 .ac{color:var(--brand-text)}
.rh-tx .lead{width:0;min-width:100%;max-width:none;color:var(--fg-muted)}
.rh-acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:4px}
.rh-num{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;width:100%;margin-top:24px;padding-top:28px;border-top:1px solid var(--border)}
.rh-num div{display:flex;flex-direction:column;gap:6px}
.rh-num b{font-size:var(--text-h2);font-weight:500;line-height:1}
.rh-num span{font-family:var(--font-mono);font-size:var(--text-mono-micro);color:var(--fg-subtle)}
@media (min-width:961px){.stack{z-index:2;margin-top:-94px;padding-top:0}.stack .marquee{margin-top:0}.rh-dica{bottom:150px}}
@media (max-width:1100px){.rh-tx{grid-column:5/13}}
@media (max-width:960px){
  .rh{display:block;min-height:0;padding:72px 0 48px}
  .rh-foto{position:relative;width:100%;height:auto;aspect-ratio:4/3}
  .rh-foto img{object-position:15% 40%}
  .rh-foto::after{background:linear-gradient(180deg,rgba(5,5,5,.4) 0%,rgba(5,5,5,0) 25%,rgba(5,5,5,0) 55%,var(--bg) 100%)}
  .rh-cod,.rh-dica{display:none}
  .rh .wrap{margin-top:-48px}.rh-tx{grid-column:1/-1;justify-self:stretch;width:auto}.rh-h1 .ln{white-space:normal}
}
@media (max-width:640px){.rh-num{gap:12px}.rh-num b{font-size:var(--text-h3)}.rh-acts{flex-direction:column;align-items:stretch;width:100%}.rh-acts .btn{justify-content:center}}

@media (max-width:1100px){
  .vi-palco{flex-direction:column;min-height:0;gap:40px}
  .vi-tiles{position:relative;inset:auto;order:2;width:100%;display:flex;flex-wrap:wrap;justify-content:center;gap:20px}
  .tl{position:static;transform:none!important}
  .vc-in{grid-template-columns:1fr}.vc-lado{display:none}
}
@media (max-width:960px){
  .vh-palco{grid-template-columns:1fr;max-width:460px}.hc-e,.hc-d{display:none}
  .vt-painel{padding:24px 24px 0}.vt-jan{grid-template-columns:1fr}.vt-menu{display:none}.vt-top .busca{display:none}.vt-grid{grid-template-columns:1fr}
  .vt-plat{grid-template-columns:repeat(2,minmax(0,1fr))}
  .bento{grid-template-columns:1fr}.bt,.bt.l{grid-column:1/-1}
  .vps-linha{left:20px}
  .vp{grid-template-columns:40px minmax(0,1fr);row-gap:20px;column-gap:20px}
  .vp-no,.vp.inv .vp-no{grid-column:1;grid-row:1}
  .vp-tx,.vp.inv .vp-tx{grid-column:2;grid-row:1;justify-self:start}
  .vp-vis,.vp.inv .vp-vis{grid-column:2;grid-row:2;justify-self:start}
}
@media (max-width:640px){
  .vh-acts{flex-direction:column;align-items:stretch;width:100%}.vh-acts .btn{justify-content:center;white-space:normal;text-align:center}
  .vh-palco{max-width:100%}.hc{min-width:0}.hc-m .pd .vl{display:none}
  .tl svg{width:52px;height:52px;padding:13px}
  .vt-kpis{grid-template-columns:1fr 1fr}.vt-kpis .kp:last-child{display:none}
  .vt-plat{grid-template-columns:1fr}
  .il{height:240px}.ap-fone{width:120px}.ds-g{grid-template-columns:110px minmax(0,1fr)}
  .vps{gap:64px}
}
"""
css += r'''
/* hero: título um degrau menor, 3 frentes com fios e faixa de clientes na base (2026-11-27) */
.rh{padding-bottom:160px}
.rh-tx{min-width:597px;gap:22px}
.rh-h1{font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing)}
.rh-fr{list-style:none;margin:4px 0 0;padding:0;width:100%;counter-reset:none}
.rh-fr li{border-top:1px solid var(--border-strong)}
.rh-fr li:last-child{border-bottom:1px solid var(--border-strong)}
.rh-fr a{display:flex;align-items:center;gap:16px;padding:13px 0;font-size:var(--text-body);color:var(--fg);transition:color var(--dur-fast),padding-left var(--dur-base) var(--ease-out)}
.rh-fr a span{font-family:var(--font-mono);font-size:var(--text-label);color:var(--brand-text)}
.rh-fr a:hover{padding-left:6px;color:var(--brand-text)}
.rh-acts{margin-top:6px}
.rh-faixa{position:absolute;left:0;right:0;bottom:0;z-index:2}
.rh-faixa .wrap{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:center;min-height:96px;border-top:1px solid rgba(255,255,255,.1)}
.rh-faixa span{grid-column:1/4;white-space:nowrap;font-family:var(--font-mono);font-size:var(--text-mono-micro);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--fg-subtle)}
.rh-fl{grid-column:4/13;display:flex;justify-content:space-between;align-items:center;gap:24px}
.rh-fl img{width:auto;height:26px;filter:brightness(0) invert(1);opacity:.45;transition:opacity var(--dur-fast)}
.rh-fl img:hover{opacity:.9}
@media (min-width:961px){.rh .rh-dica{bottom:120px}}
@media (max-width:1100px){.rh-tx{min-width:0}}
@media (max-width:960px){
  .rh{padding-bottom:0}
  .rh-faixa{position:static;margin-top:48px}
  .rh-faixa .wrap{row-gap:16px;padding-block:24px}.rh-faixa span,.rh-fl{grid-column:1/-1}
  .rh-fl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}.rh-fl img{width:100%;max-width:120px;height:auto}
}
'''
css += r'''
/* hero na capa do usuário (2026-11-27): bloco nas colunas 6 a 12 alinhado à esquerda, título em ciano, subtítulo maior */
.rh{padding-bottom:72px}
.rh-tx{justify-self:start;width:auto;min-width:0;gap:26px}
.rh-olho.rh-capa{display:inline-flex;align-items:center;gap:12px;font-family:var(--font-sans);font-weight:600;color:var(--brand-text)}
.rh-olho.rh-capa::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--brand)}
.rh-h1{font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing);color:var(--fg)}
.rh-h1 .ac{color:inherit}
/* véu preto da direita para a esquerda sobre a foto, para dar leitura ao texto */
.rh-foto::after{background:linear-gradient(270deg,var(--bg) 0%,rgba(5,5,5,.7) 24%,rgba(5,5,5,.45) 46%,rgba(5,5,5,0) 68%),linear-gradient(180deg,rgba(5,5,5,.55) 0%,rgba(5,5,5,0) 22%,rgba(5,5,5,0) 70%,var(--bg) 100%)}
.rh-tx .lead{font-size:var(--text-lead);line-height:var(--text-lead--line-height);color:var(--fg-muted)}
.rh-acts{margin-top:8px}
@media (max-width:960px){.rh-h1 .ln{white-space:normal}.rh-tx .lead{font-size:var(--text-lead)}}
'''
css += r'''
/* hero: código vivo nos vazios e cards flutuantes de UI (2026-11-27) */
.rh-viva{position:absolute;inset:0;z-index:1;pointer-events:none}
.rh-viva .wrap{height:100%;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;grid-template-rows:auto 1fr auto}
.cv{margin:0;font-family:var(--font-mono);font-size:var(--text-caption);line-height:1.8;color:var(--color-light-near);opacity:.42;white-space:pre;overflow:hidden;min-height:5.4em}
.cv-top{grid-column:6/13;grid-row:1;margin-top:104px}
.cv-bot{grid-column:6/13;grid-row:3;margin-bottom:40px}
.cv .car{display:inline-block;width:.55em;height:1.05em;vertical-align:-.15em;background:var(--brand);animation:pisca var(--dur-cinematic) steps(2) infinite}
@keyframes pisca{50%{opacity:0}}
.rh-cards{position:absolute;inset:0;z-index:2;pointer-events:none}
.uc{position:absolute;display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:var(--radius-lg);background:rgba(5,5,5,.72);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1),0 24px 48px -20px rgba(0,0,0,.9);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);font-size:var(--text-caption);color:var(--fg);transition:transform var(--dur-slow) var(--ease-out),opacity var(--dur-slow) var(--ease-out);opacity:0}
.rh.uc-on .uc{opacity:1}
.uc small{display:block;font-size:var(--text-mono-micro);color:var(--fg-subtle)}
.uc b{font-weight:600}
.uc-int{left:4%;top:16%}
.uc-ic{display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:rgba(61,220,151,.14);color:var(--color-neon-green)}
.uc-ic .ico{width:16px;height:16px}
.uc-dep{left:5%;top:66%;flex-direction:column;align-items:flex-start;gap:6px;min-width:210px}
.uc-t{display:flex;align-items:center;gap:8px;font-weight:600}
.uc-t i{width:7px;height:7px;border-radius:50%;background:var(--color-neon-green)}
.uc-br{display:block;width:100%;height:4px;border-radius:var(--radius-pill);background:rgba(255,255,255,.08);overflow:hidden}
.uc-br i{display:block;height:100%;width:100%;background:var(--color-neon-green)}
.uc-dash{left:25%;top:72%;flex-direction:column;align-items:flex-start;gap:4px;min-width:170px}
.uc-dash b{font-size:var(--text-h4)}
.uc-dash em{font-style:normal;font-size:var(--text-mono-micro);color:var(--color-neon-green)}
.uc-bars{display:flex;align-items:flex-end;gap:5px;height:34px;width:100%;margin-top:4px}
.uc-bars i{flex:1;border-radius:var(--radius-xs) var(--radius-xs) 0 0;background:linear-gradient(180deg,var(--color-light-near),var(--brand))}
@media (max-width:1100px){.rh-cards{display:none}}
@media (max-width:960px){.rh-viva{display:none}}
'''
css += r'''
/* hero: cards de UI em linha sob os botões, nas colunas 6 a 12 (2026-11-27) */
.rh-tx{justify-self:stretch;grid-column:1/7;gap:20px}
.rh-ucs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;width:100%;margin-top:14px}
.uc2{display:flex;flex-direction:column;gap:8px;padding:18px 20px;border-radius:var(--radius-lg);background:rgba(5,5,5,.72);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
.uc2-l{font-family:var(--font-mono);font-size:var(--text-mono-micro);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--fg-subtle)}
.uc2 b{font-weight:600;font-size:var(--text-body);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.uc2-v{display:flex;align-items:center;gap:10px;height:28px;font-size:var(--text-caption);color:var(--fg-muted)}
.uc2-v.uc2-ok{color:var(--color-neon-green)}
.uc2-v .ico{width:16px;height:16px}
.uc2-br{flex:1;height:4px;border-radius:var(--radius-pill);background:var(--color-neon-green)}
.uc2-bars{flex:1;display:flex;align-items:flex-end;gap:4px;height:28px}
.uc2-bars i{flex:1;border-radius:var(--radius-xs) var(--radius-xs) 0 0;background:linear-gradient(180deg,var(--color-light-near),var(--brand))}
.uc2-v em{font-style:normal;color:var(--color-neon-green)}
@media (max-width:640px){.rh-ucs{grid-template-columns:1fr}}
'''
css += r'''
/* rh-espelho · hero espelhado: foto à direita no hero inteiro, texto nas colunas 1 a 6 (2026-11-29) */
.rh-foto{left:0;right:0;width:auto}
.rh-foto img{left:auto;top:auto;right:0;bottom:12%;width:auto;height:80%;max-width:none;object-fit:initial;object-position:initial;-webkit-mask-image:linear-gradient(180deg,#000 72%,transparent 100%);mask-image:linear-gradient(180deg,#000 72%,transparent 100%)}
.rh-foto::after{background:linear-gradient(90deg,var(--bg) 0%,rgba(5,5,5,.7) 32%,rgba(5,5,5,.3) 46%,rgba(5,5,5,0) 58%),linear-gradient(180deg,var(--bg) 0%,rgba(5,5,5,0) 30%,rgba(5,5,5,0) 72%,var(--bg) 100%)}
.rh-cod{padding-left:48%}
@media (max-width:960px){
  .rh-tx{grid-column:1/-1}
  .rh-foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:72% 40%;-webkit-mask-image:none;mask-image:none}
  .rh-foto::after{background:linear-gradient(180deg,rgba(5,5,5,.4) 0%,rgba(5,5,5,0) 25%,rgba(5,5,5,0) 55%,var(--bg) 100%)}
}
'''
css += r'''
/* blocos_softdesign (2026-11-29) */
.sd-cab{display:flex;flex-direction:column;align-items:center;gap:16px;max-width:820px;margin:0 auto 56px;text-align:center}
.sd-tag{display:inline-flex;align-items:center;height:26px;padding:0 12px;border-radius:var(--radius-pill);font-family:var(--font-mono);font-size:var(--text-mono-micro);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--color-light-near);background:rgba(0,172,229,.12)}
.sd-dec-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:start}
.sd-dec-f{grid-column:1/8;font-size:var(--text-h3);line-height:var(--text-h3--line-height);letter-spacing:var(--text-h3--letter-spacing);font-weight:600;color:var(--fg)}
.sd-dec-f .ac{color:var(--brand-text)}
.sd-dec-p{grid-column:9/13;color:var(--fg-muted)}
.sd-num-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.sd-n{display:flex;flex-direction:column;gap:10px;padding:28px;border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)}
.sd-n b{font-size:var(--text-h2);line-height:1;font-weight:600;letter-spacing:var(--text-h2--letter-spacing);color:var(--brand-text)}
.sd-n span{font-size:var(--text-h4);font-weight:500}
.sd-n small{font-size:var(--text-small);color:var(--fg-muted)}
.sd-tabs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-bottom:16px}
.sd-tab{height:72px;padding:0 20px;border:0;border-radius:var(--radius-lg);background:none;box-shadow:inset 0 0 0 1px var(--border-strong);color:var(--fg-muted);font:inherit;font-size:var(--text-body);font-weight:500;cursor:pointer;transition:color var(--dur-fast),box-shadow var(--dur-fast),background-color var(--dur-fast)}
.sd-tab:hover{color:var(--fg)}
.sd-tab[aria-selected="true"]{color:var(--fg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgba(0,172,229,.6)}
.sd-tab:focus-visible{outline:0;box-shadow:0 0 0 3px rgba(0,172,229,.45)}
.sd-pans{border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)}
.sd-pan{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;padding:48px}
.sd-pan[hidden]{display:none}
.sd-pan.in{animation:cfEntra var(--dur-base) var(--ease-out)}
.sd-pan-l{grid-column:1/6;display:flex;flex-direction:column;align-items:flex-start;gap:16px}
.sd-pan-l p{color:var(--fg-muted)}
.sd-pan-l .btn{margin-top:8px}
.sd-pan-r{grid-column:7/13;list-style:none;margin:0;padding:0}
.sd-pan-r li{display:flex;align-items:center;gap:14px;padding:16px 0;border-bottom:1px solid var(--border);font-size:var(--text-body)}
.sd-pan-r li:first-child{border-top:1px solid var(--border)}
.sd-pan-r li i{width:8px;height:8px;border-radius:var(--radius-xs);background:var(--brand);flex:none}
.sd-lista{list-style:none;margin:0 auto;padding:0;max-width:960px;border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)}
.sd-lista li{display:flex;align-items:flex-start;gap:24px;padding:28px 36px}
.sd-lista li + li{border-top:1px solid var(--border)}
.sd-lista .n{font-family:var(--font-mono);font-size:var(--text-label);color:var(--brand-text)}
.sd-lista h3{margin:4px 0 6px}
.sd-lista p{color:var(--fg-muted);font-size:var(--text-small)}
.sd-fx-c{display:flex;justify-content:space-between;align-items:center;gap:32px;padding:40px 48px;border-radius:var(--radius-lg);background:radial-gradient(70% 140% at 100% 50%,rgba(0,172,229,.22),rgba(0,172,229,0) 65%),linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)}
.sd-fx-c p{margin-top:8px;color:var(--fg-muted)}
.sd-logos{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;justify-content:center;gap:16px}
.sd-logos li{display:grid;place-items:center;width:calc((100% - 64px) / 5);height:96px;border-radius:var(--radius-lg);box-shadow:inset 0 0 0 1px var(--border)}
.sd-logos img{width:auto;height:30px;filter:brightness(0) invert(1);opacity:.55;transition:opacity var(--dur-fast)}
.sd-logos li:hover img{opacity:.95}
.sd-cred-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.sd-cr{display:flex;flex-direction:column;align-items:flex-start;gap:14px;padding:32px;border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)}
.sd-cr p{color:var(--fg-muted);font-size:var(--text-small)}
.sd-pq-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:center}
.sd-pq-tx{grid-column:1/6;display:flex;flex-direction:column;gap:32px}
.sd-pq-l{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:24px}
.sd-pq-l li{display:flex;align-items:flex-start;gap:14px}
.sd-pq-l li > .ico{flex:none;width:20px;height:20px;margin-top:2px;color:var(--brand)}
.sd-pq-l p{margin-top:4px;color:var(--fg-muted);font-size:var(--text-small)}
.sd-pq-vis{grid-column:7/13;position:relative;display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:32px;border-radius:var(--radius-panel);background:radial-gradient(70% 80% at 70% 20%,rgba(0,172,229,.2),rgba(0,172,229,0) 70%),linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950))}
.sd-pq-a,.sd-pq-b{display:flex;flex-direction:column;align-items:flex-start;gap:12px}
.sd-pq-a .cob{width:100%}
.sd-pq-b{gap:8px}
.sd-pq-b .pd{width:100%;grid-template-columns:28px minmax(0,1fr) auto}
.sd-pq-b .pd .vl{display:none}
@media (max-width:960px){
  .sd-dec-f,.sd-dec-p{grid-column:1/-1}.sd-dec-g{row-gap:20px}
  .sd-num-g{grid-template-columns:1fr 1fr}
  .sd-tabs{grid-template-columns:1fr 1fr}
  .sd-pan{padding:28px;row-gap:28px}.sd-pan-l,.sd-pan-r{grid-column:1/-1}
  .sd-lista li{padding:24px}
  .sd-fx-c{flex-direction:column;align-items:flex-start;padding:28px}
  .sd-logos li{width:calc((100% - 32px) / 3)}
  .sd-cred-g{grid-template-columns:1fr}
  .sd-pq-tx,.sd-pq-vis{grid-column:1/-1}.sd-pq-g{row-gap:40px}
}
@media (max-width:640px){.sd-num-g,.sd-tabs{grid-template-columns:1fr}.sd-tab{height:56px}.sd-logos li{width:calc((100% - 16px) / 2)}.sd-pq-vis{grid-template-columns:1fr;padding:20px}}
'''
css += r'''
/* cards_plataformas (2026-11-29): diagramação dos cards de número da SoftDesign, no preto da Rumo */
.tp-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.tp{position:relative;isolation:isolate;overflow:hidden;display:flex;flex-direction:column;align-items:flex-start;padding:32px;border-radius:var(--radius-panel);background:linear-gradient(160deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgba(255,255,255,.08);transition:transform var(--dur-base) var(--ease-out),box-shadow var(--dur-base) var(--ease-out);outline:0}
.tp > *:not(.giro){position:relative;z-index:1}
.tp .giro::after{background:linear-gradient(160deg,var(--color-ink-925),var(--color-ink-950))}
.tp:hover,.tp:focus-visible{transform:translateY(-4px);box-shadow:0 30px 60px -30px rgba(0,172,229,.5)}
.tp:hover .giro,.tp:focus-visible .giro{opacity:1}
.tp:hover .ict,.tp:focus-visible .ict{background:var(--brand);color:var(--on-brand);box-shadow:0 0 0 6px rgba(0,172,229,.12),0 0 28px -6px rgba(0,172,229,.7)}
.tp .ict{margin-bottom:28px}
.tp-n{font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing);font-weight:600;color:var(--fg)}
.tp-t{margin:14px 0 0;min-height:3.6em;font-size:var(--text-h3);line-height:var(--text-h3--line-height);letter-spacing:var(--text-h3--letter-spacing);font-weight:500;color:var(--fg)}
.tp p{margin-top:28px;color:var(--fg-muted);font-size:var(--text-small)}
@media (max-width:1100px){.tp-g{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){.tp-g{grid-template-columns:1fr}.tp{padding:28px}}
'''
css += r'''
/* plataformas no hero (2026-11-29): texto no alto e os 4 cards logo abaixo; borda com cor por card, girando em revezamento */
.rh{flex-direction:column;align-items:stretch;justify-content:flex-start;padding:150px 0 72px}
.rh > .wrap{width:100%}
.rh .rh-tp{position:relative;z-index:2;display:block;margin-top:64px;width:100%;pointer-events:auto}
@media (min-width:961px){.rh-foto img{top:80px;bottom:auto;height:min(80vh,720px)}}
.tp .giro{opacity:0;animation:revez calc(var(--dur-cinematic) * 12) linear infinite}
.tp:nth-child(2) .giro,.tp:nth-child(2) .giro::before{animation-delay:calc(var(--dur-cinematic) * 3)}
.tp:nth-child(3) .giro,.tp:nth-child(3) .giro::before{animation-delay:calc(var(--dur-cinematic) * 6)}
.tp:nth-child(4) .giro,.tp:nth-child(4) .giro::before{animation-delay:calc(var(--dur-cinematic) * 9)}
.tp:hover .giro,.tp:focus-visible .giro{opacity:0}
.tp:nth-child(2) .giro::before{background:conic-gradient(from 0deg,rgba(61,220,151,0) 0deg,rgba(61,220,151,0) 200deg,rgba(61,220,151,.45) 260deg,var(--color-neon-green) 320deg,var(--color-light-core) 345deg,rgba(61,220,151,0) 360deg)}
.tp:nth-child(3) .giro::before{background:conic-gradient(from 0deg,rgba(155,140,255,0) 0deg,rgba(155,140,255,0) 200deg,rgba(155,140,255,.45) 260deg,var(--color-neon-violet) 320deg,var(--color-light-core) 345deg,rgba(155,140,255,0) 360deg)}
.tp:nth-child(4) .giro::before{background:conic-gradient(from 0deg,rgba(155,140,255,0) 0deg,rgba(155,140,255,0) 200deg,var(--color-neon-violet) 270deg,var(--brand) 320deg,var(--color-light-core) 345deg,rgba(0,172,229,0) 360deg)}
@keyframes revez{0%{opacity:0}3%{opacity:1}22%{opacity:1}27%{opacity:0}100%{opacity:0}}
@media (prefers-reduced-motion:reduce){.tp .giro{animation:none;opacity:1}.tp .giro::before{animation:none}}
@media (max-width:960px){.rh{padding:72px 0 48px}.rh-tp{margin-top:40px}}
'''
css += r'''
/* cards_compactos (2026-11-29): hierarquia abaixo do título do hero (48px): nome 20px, subtítulo 15px, texto 13px */
.rh .rh-tp{margin-top:48px}
.tp-g{gap:16px}
.tp{padding:22px 24px;border-radius:var(--radius-lg)}
.tp-h{display:flex;align-items:center;gap:12px}
.tp .ict{margin-bottom:0}
.tp-n{font-size:var(--text-h4);line-height:var(--text-h4--line-height);letter-spacing:var(--text-h4--letter-spacing)}
.tp-t{margin:16px 0 0;min-height:0;font-size:var(--text-button);line-height:var(--text-small--line-height);letter-spacing:0;font-weight:500;color:var(--fg)}
.tp p{margin-top:6px;font-size:var(--text-caption);line-height:var(--text-caption--line-height)}
.tp:hover,.tp:focus-visible{transform:translateY(-3px)}
'''
css += r'''
/* hero_indicadores (2026-11-29): linha de indicadores sob os botões, colunas 1 a 6 */
.rh-ind{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));width:100%;margin-top:20px;padding-top:20px;border-top:1px solid var(--border)}
.rh-ind div{display:flex;flex-direction:column;gap:4px;padding-right:16px}
.rh-ind div + div{padding-left:16px;box-shadow:inset 1px 0 0 var(--border)}
.rh-ind b{font-size:var(--text-h3);line-height:1.1;letter-spacing:var(--text-h3--letter-spacing);font-weight:600;color:var(--fg)}
.rh-ind span{font-size:var(--text-caption);color:var(--fg-muted)}
.rh .rh-tp{margin-top:72px}
@media (max-width:640px){.rh-ind{grid-template-columns:1fr 1fr;row-gap:16px}.rh-ind div:nth-child(3){padding-left:0;box-shadow:none}}
'''
T = troca(T, '</style></head>', css + '</style></head>')

# ------------------------------------------------------------------ JavaScript
js = r"""/* ---------- serviços: o destaque (borda girando e leve inclinação) passa para o card sob o cursor ---------- */
(function servicos2(){
  const g = $('#s2Grade'); if (!g) return;
  const cs = $$('.s2c', g), marcar = c => cs.forEach(x => x.classList.toggle('on', x === c));
  cs.forEach(c => { c.addEventListener('pointerenter', () => marcar(c)); c.addEventListener('focusin', () => marcar(c)); });
  g.addEventListener('pointerleave', () => marcar(cs[0]));
})();

/* ---------- processo: a linha acende e as etapas ligam em sequência, uma vez, ao entrar na tela ---------- */
(function processo2(){
  const ol = $('#p2l'), luz = $('#p2Luz'); if (!ol) return;
  const ps = $$('.p2', ol), tudo = () => { luz.style.transform = 'scaleX(1)'; ps.forEach(p => p.classList.add('on')); };
  if (reduce || !('IntersectionObserver' in window)) { tudo(); return; }
  const io = new IntersectionObserver(es => { if (!es[0].isIntersecting) return; io.disconnect(); luz.style.transform = 'scaleX(1)'; ps.forEach((p, i) => setTimeout(() => p.classList.add('on'), 250 * i)); }, { threshold: .4 });
  io.observe(ol);
})();

/* ---------- necessidade: a aba da etapa visível fica marcada ---------- */
(function abasNecessidade(){
  const as = $$('.nec-bar nav a'); if (!as.length || !('IntersectionObserver' in window)) return;
  const marcar = id => as.forEach(a => a.classList.toggle('on', a.dataset.e === id));
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) marcar(e.target.id); }), { rootMargin: '-45% 0px -50% 0px' });
  as.forEach(a => { const el = document.getElementById(a.dataset.e); if (el) io.observe(el); });
})();

/* ---------- serviços em abas (referência SoftDesign) ---------- */
(function abasServicos(){
  const ts = $$('.sd-tab'); if (!ts.length) return;
  const ir = (t, foco) => { ts.forEach(x => { const on = x === t; x.setAttribute('aria-selected', on ? 'true' : 'false'); x.tabIndex = on ? 0 : -1; const pn = $('#' + x.getAttribute('aria-controls')); pn.hidden = !on; if (on) { pn.classList.remove('in'); void pn.offsetWidth; pn.classList.add('in'); } }); if (foco) t.focus(); };
  ts.forEach((t, i) => { t.addEventListener('click', () => ir(t)); t.addEventListener('keydown', e => { const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { e.preventDefault(); ir(ts[(i + d + ts.length) % ts.length], true); } }); });
})();

/* ---------- hero: a foto revela o código sob o cursor ---------- */
(function heroCodigo(){
  const foto = $('#rhFoto'), cod = $('#rhCod'); if (!foto || !cod) return;
  if (reduce || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  let tx = 0, ty = 0, x = 0, y = 0, ativo = false, raf = 0;
  const passo = () => { x += (tx - x) * .18; y += (ty - y) * .18; cod.style.setProperty('--mx', x.toFixed(1) + 'px'); cod.style.setProperty('--my', y.toFixed(1) + 'px'); raf = (Math.abs(tx - x) + Math.abs(ty - y) > .5) ? requestAnimationFrame(passo) : 0; };
  foto.addEventListener('pointermove', e => {
    const r = foto.getBoundingClientRect(); tx = e.clientX - r.left; ty = e.clientY - r.top;
    if (!ativo) { ativo = true; x = tx; y = ty; cod.classList.add('on'); }
    if (!raf) raf = requestAnimationFrame(passo);
  });
  foto.addEventListener('pointerleave', () => { ativo = false; cod.classList.remove('on'); });
})();

/* ---------- hero: os três cards acompanham o cursor com uma leve inclinação ---------- */
(function cardsHero(){
  const palco = $('#vhPalco'); if (!palco || reduce || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  const cs = $$('.hc', palco), base = { 'hc-e': [36, -8], 'hc-m': [0, 0], 'hc-d': [36, 8] };
  const hero = $('#hero');
  hero.addEventListener('pointermove', e => {
    const r = hero.getBoundingClientRect(), dx = (e.clientX - r.left) / r.width - .5, dy = (e.clientY - r.top) / r.height - .5;
    cs.forEach(c => { const k = c.classList[1], [ty, rz] = base[k] || [0, 0], f = k === 'hc-m' ? 10 : 18; c.style.transform = 'translate(' + (dx * f) + 'px,' + (ty + dy * f) + 'px) rotate(' + rz + 'deg) rotateX(' + (-dy * 6) + 'deg) rotateY(' + (dx * 8) + 'deg)'; });
  });
  hero.addEventListener('pointerleave', () => cs.forEach(c => { c.style.transform = ''; }));
})();

/* ---------- tela do sistema: entra inclinada e endireita conforme a rolagem (referência Veylo) ---------- */
(function telaSistema(){
  const p = $('#vtPainel'), j = $('#vtJan'); if (!p || !j) return;
  if (reduce) { p.classList.add('in'); return; }
  const tick = () => { const r = p.getBoundingClientRect(), h = innerHeight, k = Math.min(1, Math.max(0, (h - r.top) / (h * .75))); j.style.transform = 'rotateX(' + ((1 - k) * 18).toFixed(2) + 'deg) scale(' + (.92 + k * .08).toFixed(3) + ')'; if (k > .6) p.classList.add('in'); };
  addEventListener('scroll', tick, { passive: true }); addEventListener('resize', tick); tick();
})();

/* ---------- bento e chamada final: as telas animam uma vez ao entrar na tela ---------- */
(function telas(){
  const alvos = $$('.bt, .vc'); if (!alvos.length) return;
  if (reduce || !('IntersectionObserver' in window)) { alvos.forEach(a => a.classList.add('vis')); return; }
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('vis'); io.unobserve(e.target); } }), { threshold: .35 });
  alvos.forEach(a => io.observe(a));
})();

/* ---------- tecnologias: cada categoria acende as suas tecnologias ---------- */
(function tecnologias(){
  const palco = $('#viPalco'); if (!palco) return;
  const ts = $$('.tl', palco), cs = $$('.ch', palco), desc = $('#viDesc'), padrao = desc.textContent;
  let fixa = null;
  const acender = c => {
    palco.classList.toggle('foco', !!c);
    ts.forEach(t => t.classList.toggle('on', t.dataset.c === c));
    cs.forEach(b => b.classList.toggle('on', b.dataset.c === c));
    const b = cs.find(x => x.dataset.c === c); desc.textContent = b ? b.title + '.' : padrao;
  };
  cs.forEach(b => {
    b.addEventListener('pointerenter', () => acender(b.dataset.c));
    b.addEventListener('pointerleave', () => acender(fixa));
    b.addEventListener('focus', () => acender(b.dataset.c));
    b.addEventListener('blur', () => acender(fixa));
    b.addEventListener('click', () => { fixa = fixa === b.dataset.c ? null : b.dataset.c; acender(fixa); });
  });
  ts.forEach(t => { t.style.transform = 'translate(-50%,-50%) rotate(' + t.dataset.r + 'deg)'; });
})();

/* ---------- como trabalhamos: a linha acende conforme a rolagem e cada etapa liga ao ser alcançada ---------- */
(function processo(){
  const ol = $('#vps'), luz = $('#vpsLuz'); if (!ol) return;
  const ps = $$('.vp', ol);
  if (reduce) { luz.style.transform = 'scaleY(1)'; ps.forEach(p => p.classList.add('on')); return; }
  const tick = () => {
    const r = ol.getBoundingClientRect(), meio = innerHeight * .55, k = Math.min(1, Math.max(0, (meio - r.top) / r.height));
    luz.style.transform = 'scaleY(' + k.toFixed(3) + ')';
    ps.forEach(p => { const n = p.querySelector('.vp-no').getBoundingClientRect(); p.classList.toggle('on', n.top + n.height / 2 < meio); });
  };
  addEventListener('scroll', tick, { passive: true }); addEventListener('resize', tick); tick();
})();

/* ---------- abertura: os números contam ao entrar na tela ---------- */"""
T = troca(T, "/* ---------- abertura: os números contam ao entrar na tela ---------- */", js)

io.open(os.path.join(aqui, 'modelo.html'), 'w', encoding='utf-8').write(T)
print('ok', len(T))
