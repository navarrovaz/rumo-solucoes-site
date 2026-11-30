# Monta scratchpad/ia/modelo.html: blocos comuns do modelo da Terceirização + seções da página de IA.
#   python montar.py
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
T = io.open(os.path.join(aqui, '..', 'terceirizacao', 'modelo.html'), encoding='utf-8').read()

def entre(a, b, s=T):
    i = s.index(a); j = s.index(b, i)
    return s[i:j]

def svg(d, cls='ico'):
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, d)

SETA = svg('<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>')
CHK = '<path d="M20 6 9 17l-5-5"/>'

# ------------------------------------------------------------------ cabeça
head = (r'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Inteligência Artificial · Rumo Soluções</title>
<meta name="description" content="Agentes de IA construídos sob medida e integrados ao ERP, ao CRM e aos sistemas que a sua empresa já usa. Rumo AI, o braço de inteligência artificial da Rumo.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="../../design-system/tokens.css">
<style>
/* Inteligência Artificial (Rumo AI): grid de 12 colunas do .wrap (1440px), acento ciano da marca (2.5), rede de partículas no hero (padrão 05). Valores em design-system/tokens.css · design system v0.8.3 */
:root{color-scheme:dark}
/*CSS_BASE*/

''')
comum = entre('/* ---------- estrutura comum ---------- */', '/* hero: o mesmo contorno neon')
hero_base = entre('.th{position:relative', '.bento{display:grid')
etapas_faq_form = entre('/* ---------- S05 · como funciona: quatro etapas', '/* ---------- responsivo ---------- */')
contorno = r'''/* contorno neon que segue o cursor (M20) */
.lum::before,.lum::after{content:"";position:absolute;inset:0;z-index:3;border-radius:inherit;padding:1px;pointer-events:none;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.lum::before{background:linear-gradient(180deg,rgba(255,255,255,.08),rgba(255,255,255,.03));transition:background-color var(--dur-base) var(--ease-out)}
.lum::after{background:radial-gradient(260px circle at var(--mx,50%) var(--my,0%),rgba(242,251,255,.95),rgba(0,172,229,.9) 24%,rgba(0,172,229,0) 70%);opacity:0;transition:opacity var(--dur-base) var(--ease-out)}
.lum.luz::after{opacity:1}
.lum.hov::before{background:rgba(0,172,229,.35)}
.lum.hov{box-shadow:0 0 44px -14px rgba(0,172,229,.5)}

'''

css = r'''/* ---------- S02 · hero: texto à esquerda, console do agente à direita, rede de partículas ao fundo ---------- */
.th.ia{padding:150px 0 var(--section-y);min-height:860px}
.ia-rede{position:absolute;inset:0;z-index:-1;pointer-events:none}
.ia-rede canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.ia-veu{position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(46% 62% at 22% 46%,rgba(5,5,5,.94) 0%,rgba(5,5,5,.8) 45%,rgba(5,5,5,0) 100%),linear-gradient(180deg,rgba(5,5,5,0) 70%,var(--bg) 100%)}
.ia-hero{align-items:center;min-height:560px}
.ia-hero .tx{grid-column:1/7;display:flex;flex-direction:column;align-items:flex-start;gap:24px}
.ia-hero .tx .lead{max-width:520px}
.ia-hero .acts{justify-content:flex-start}
.ia-hero .ln{display:block}
.cons{grid-column:8/13;padding:0;background:rgba(11,11,11,.86);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}
.cons-h{display:flex;justify-content:space-between;align-items:center;padding:16px 20px;border-bottom:1px solid var(--border)}
.cons-h .ag{display:flex;align-items:center;gap:12px}
.cons-h .ag b{font-weight:500;font-size:var(--text-small)}
.cons .cir{width:36px;height:36px;border-radius:50%;flex:none;display:grid;place-items:center;background:var(--brand);color:var(--on-brand)}
.cons .cir .ico{width:18px;height:18px}
.msgs{padding:20px;display:flex;flex-direction:column;gap:12px;min-height:332px}
.msg{max-width:84%;padding:12px 16px;border-radius:var(--radius-lg);font-size:var(--text-small);line-height:1.5;opacity:0;transform:translateY(8px);transition:opacity var(--dur-base) var(--ease-out),transform var(--dur-base) var(--ease-out)}
.msg.on{opacity:1;transform:none}
.msg.cli{align-self:flex-end;background:var(--color-ink-800);color:var(--fg)}
.msg.age{align-self:flex-start;background:rgba(0,172,229,.12);box-shadow:inset 0 0 0 1px rgba(0,172,229,.3);color:var(--fg)}
.msg.sis{align-self:center;max-width:none;display:inline-flex;align-items:center;gap:8px;padding:8px 14px;border-radius:var(--radius-pill);background:none;box-shadow:inset 0 0 0 1px var(--border);font-family:var(--font-mono);font-size:var(--text-mono-micro);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--brand-text)}
.msg.sis .ico{width:13px;height:13px}
.msg .car{display:inline-block;width:2px;height:1em;margin-left:2px;vertical-align:-2px;background:var(--brand);animation:pisca var(--dur-cinematic) steps(1) infinite}
@keyframes pisca{50%{opacity:0}}
.cons-p{display:flex;align-items:center;gap:10px;padding:14px 20px;border-top:1px solid var(--border);color:var(--fg-subtle);font-size:var(--text-small)}
.cons-p span{flex:1}
.cons-p .rep{display:inline-flex;align-items:center;gap:6px;height:32px;padding:0 12px;border:0;border-radius:var(--radius-pill);background:none;box-shadow:inset 0 0 0 1px var(--border);color:var(--fg-muted);font-size:var(--text-caption);cursor:pointer;transition:color var(--dur-fast),box-shadow var(--dur-fast)}
.cons-p .rep:hover{color:var(--fg);box-shadow:inset 0 0 0 1px var(--border-strong)}
.cons-p .rep .ico{width:13px;height:13px}

/* ---------- S03 · manifesto ---------- */
.mani{text-align:center;max-width:980px;margin:0 auto;display:flex;flex-direction:column;align-items:center;gap:28px}
.mani p{max-width:680px}

/* ---------- S04 · agentes: doze agentes em três colunas, tudo à vista ---------- */
.agentes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:72px;row-gap:56px}
.ag-col h3{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding-bottom:18px;margin:0 0 6px;border-bottom:1px solid var(--border);font-size:var(--text-h4);font-weight:500;line-height:var(--text-h4--line-height)}
.ag-col ul{list-style:none;margin:0;padding:0}
.ag-col li a{position:relative;display:flex;flex-direction:column;gap:4px;padding:16px 0;border-bottom:1px solid rgba(255,255,255,.04);transition:transform var(--dur-base) var(--ease-out)}
.ag-col li:last-child a{border-bottom:0}
.ag-col li b{font-weight:500;color:var(--fg);display:flex;align-items:center;gap:8px}
.ag-col li b .ico{width:14px;height:14px;color:var(--brand);opacity:0;transform:translateX(-4px);transition:opacity var(--dur-fast) var(--ease-out),transform var(--dur-base) var(--ease-out)}
.ag-col li span{font-size:var(--text-small);color:var(--fg-muted)}
.ag-col li a::before{content:"";position:absolute;left:-14px;top:24px;width:6px;height:6px;border-radius:50%;background:var(--brand);opacity:0;transition:opacity var(--dur-fast) var(--ease-out)}
.ag-col li a:hover,.ag-col li a:focus-visible{transform:translateX(14px);outline:0}
.ag-col li a:hover::before,.ag-col li a:focus-visible::before{opacity:1}
.ag-col li a:hover b .ico,.ag-col li a:focus-visible b .ico{opacity:1;transform:none}

/* ---------- S10 · integração: texto e diferenciais à esquerda, diagrama à direita ---------- */
.integ{align-items:center}
.integ .l{grid-column:1/6;display:flex;flex-direction:column;align-items:flex-start;gap:20px}
.integ .l > p{color:var(--fg-muted)}
.difl{list-style:none;margin:12px 0 0;padding:0;display:flex;flex-direction:column;gap:22px}
.difl li{display:grid;grid-template-columns:44px 1fr;gap:4px 16px}
.difl .cir{grid-row:1/3;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 30% 25%,var(--color-ink-800),var(--color-ink-950) 70%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14);color:var(--brand)}
.difl .cir .ico{width:18px;height:18px}
.difl b{font-weight:500}
.difl p{grid-column:2;color:var(--fg-muted);font-size:var(--text-small)}
.diag{grid-column:7/13;padding:32px}
.diag svg{display:block;width:100%;height:auto}
.diag .ln{fill:none;stroke:rgba(127,216,245,.22);stroke-width:1.2;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset var(--dur-cinematic) var(--ease-out),stroke var(--dur-fast) var(--ease-out)}
.diag.on .ln{stroke-dashoffset:0}
.diag .ln.acesa{stroke:var(--brand);stroke-width:1.6}
.diag .nd rect{fill:var(--color-ink-950);stroke:rgba(255,255,255,.12);transition:stroke var(--dur-fast) var(--ease-out)}
.diag .nd text{fill:var(--fg-muted);font-family:var(--font-mono);font-size:13px;letter-spacing:.04em;text-transform:uppercase}
.diag .nd{cursor:default}
.diag .nd:hover rect,.diag .nd.acesa rect{stroke:var(--brand)}
.diag .nd:hover text,.diag .nd.acesa text{fill:var(--fg)}
.diag .hub circle{fill:var(--brand)}
.diag .hub .anel{fill:none;stroke:rgba(0,172,229,.35);stroke-width:1}
.diag .hub text{fill:var(--on-brand);font-family:var(--font-sans);font-size:15px;font-weight:500}
.diag .tit{fill:var(--fg-subtle);font-family:var(--font-mono);font-size:12px;letter-spacing:.08em;text-transform:uppercase}

/* ---------- S07 · produto em operação: a Sófi ---------- */
.sofi{align-items:center}
.sofi .l{grid-column:1/6;display:flex;flex-direction:column;align-items:flex-start;gap:20px}
.sofi .l p{color:var(--fg-muted)}
.sofi .quem{display:flex;flex-wrap:wrap;gap:8px;margin-top:4px}
.sofi .quem span{height:32px;padding:0 14px;display:inline-flex;align-items:center;border-radius:var(--radius-pill);box-shadow:inset 0 0 0 1px var(--border);font-size:var(--text-caption);color:var(--fg-muted)}
.fluxo-s{grid-column:7/13;padding:32px;display:grid;grid-template-columns:1fr auto 1fr auto 1fr;align-items:center;gap:16px}
.fs-col{display:flex;flex-direction:column;gap:8px}
.fs-col .tag{margin-bottom:6px}
.fs-in{display:flex;align-items:center;gap:10px;height:40px;padding:0 14px;border-radius:var(--radius-pill);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08);font-size:var(--text-small);color:var(--fg-muted);opacity:.4;transition:opacity var(--dur-base) var(--ease-out),color var(--dur-base),box-shadow var(--dur-base)}
.fs-in .ico{width:14px;height:14px;color:var(--brand)}
.fluxo-s.on .fs-in{opacity:1;color:var(--fg)}
.fs-seta{color:var(--fg-subtle)}
.fs-seta .ico{width:18px;height:18px}
.fs-meio{display:grid;place-items:center;gap:10px;text-align:center}
.fs-meio .cir{width:72px;height:72px;border-radius:50%;display:grid;place-items:center;background:var(--brand);color:var(--on-brand);box-shadow:0 0 0 8px rgba(0,172,229,.1),0 0 40px -6px rgba(0,172,229,.7)}
.fs-meio .cir .ico{width:28px;height:28px}
.fs-meio b{font-weight:500}

'''

# ------------------------------------------------------------------ responsivo
resp = r'''/* ---------- responsivo ---------- */
@media (max-width:1100px){
  .nav-links{display:none}
  .foot{grid-template-columns:1fr 1fr 1fr}
  .foot .brand{grid-column:1/-1}
  .agentes{column-gap:40px}
  .fluxo-s{grid-template-columns:1fr;justify-items:stretch}
  .fs-seta{justify-self:center;transform:rotate(90deg)}
}
@media (max-width:960px){
  .ia-hero .tx,.cons,.integ .l,.diag,.sofi .l,.fluxo-s,.cf-t,.cf-v{grid-column:1/-1}
  .cons,.diag,.fluxo-s{margin-top:40px}
  .th.ia{min-height:0}
  .agentes{grid-template-columns:1fr;row-gap:40px}
  .cf-v{margin-top:28px}
  .cf-p{padding:28px;min-height:0}
  .cf-nav{grid-template-columns:1fr 1fr;row-gap:28px}
  .cf-linha{display:none}
}
@media (max-width:640px){
  .nav-right .ai,.nav-right .btn{display:none}
  .menu-btn{display:inline-flex}
  .nav .wrap{gap:16px}
  .diag{padding:20px}
  .chips i{padding:0 10px}
  .form{padding:24px;grid-template-columns:1fr}
  .foot{grid-template-columns:1fr 1fr}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important}
  .js .rv{opacity:1;transform:none}
  .msg{opacity:1;transform:none}
  .diag .ln{stroke-dashoffset:0}
}
</style></head><body>

<div class="texture" aria-hidden="true"><span class="lines"></span><span class="grain"></span></div>
<!--MENU-->

<main id="top">

'''

# ------------------------------------------------------------------ ícones
I = {
 'bot': '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 8V4"/><path d="M9 14h.01"/><path d="M15 14h.01"/>',
 'code': '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
 'sliders': '<path d="M4 21v-7"/><path d="M4 10V3"/><path d="M12 21v-9"/><path d="M12 8V3"/><path d="M20 21v-5"/><path d="M20 12V3"/><path d="M1 14h6"/><path d="M9 8h6"/><path d="M17 16h6"/>',
 'shield': '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 'mic': '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0"/><path d="M12 18v3"/>',
 'video': '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10 5-3v10l-5-3z"/>',
 'image': '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>',
 'file': '<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4"/>',
 'chat': '<path d="M21 12a8 8 0 0 1-11.5 7.2L4 21l1.8-5.2A8 8 0 1 1 21 12z"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
 'refresh': '<path d="M21 12a9 9 0 0 1-15.5 6.2"/><path d="M3 12A9 9 0 0 1 18.5 5.8"/><path d="M18 2v4h-4"/><path d="M6 22v-4h4"/>',
}

hero = r'''<!-- S02 · Hero de página interna: texto, console do agente e rede de partículas (padrão 05) -->
<section class="th ia" id="hero" aria-labelledby="thT">
  <div class="ia-rede" aria-hidden="true"><canvas id="rede"></canvas></div>
  <div class="ia-veu" aria-hidden="true"></div>
  <div class="wrap">
    <div class="g12 ia-hero">
      <div class="tx">
        <span class="pill"><i aria-hidden="true"></i>Inteligência artificial · Rumo AI</span>
        <h1 class="display" id="thT"><span class="ln">Não usamos IA.</span><span class="ln tone">Nós construímos com ela.</span></h1>
        <p class="lead">Ecossistemas de agentes inteligentes construídos sob medida, que aprendem com os seus dados e seguem o seu processo.</p>
        <div class="acts">
          <a class="btn btn-primary" href="#proposta">Quero meu diagnóstico ''' + SETA + r'''</a>
          <a class="btn btn-secondary" href="#agentes">Ver os agentes</a>
        </div>
      </div>
      <div class="cons cd lum" id="cons">
        <div class="cons-h"><div class="ag"><span class="cir">''' + svg(I['bot']) + r'''</span><div><b>Agente qualificador</b><br><span class="tag">WhatsApp</span></div></div><span class="tag">// exemplo</span></div>
        <div class="msgs" id="msgs" aria-live="off">
          <div class="msg cli" data-t="Quero entender como funciona para a minha empresa."></div>
          <div class="msg age" data-t="Claro. Quantas pessoas atendem os seus clientes hoje?"></div>
          <div class="msg cli" data-t="Somos quatro, e o WhatsApp não para."></div>
          <div class="msg age" data-t="Entendi. Registrei o seu contato e agendei uma conversa com o time comercial."></div>
          <div class="msg sis">''' + svg(CHK) + r'''Lead qualificado · enviado ao CRM</div>
        </div>
        <div class="cons-p"><span>Conversa ilustrativa de um agente qualificador.</span><button class="rep" type="button" id="consRep" hidden>''' + svg(I['refresh']) + r'''Repetir</button></div>
      </div>
    </div>
  </div>
</section>

<!-- S03 · Manifesto: IA aplicada de verdade -->
<section class="sec" id="manifesto" aria-labelledby="mfT">
  <div class="wrap">
    <div class="mani rv">
      <span class="micro-l">Rumo AI</span>
      <h2 class="h1" id="mfT">IA aplicada de verdade. <span class="tone">Não como promessa, mas como solução.</span></h2>
      <p class="lead">Enquanto muitos só integram ferramentas prontas, a Rumo desenvolve ecossistemas próprios de IA, com agentes que operam de forma autônoma, aprendem com os dados e tomam decisões em tempo real. Tudo alinhado ao seu processo, aos seus sistemas e à sua estratégia.</p>
    </div>
  </div>
</section>

'''

AGENTES = [
 ('Vendas e marketing', 'vendas', [
   ('Qualificador 24/7', 'Converte leads pelo WhatsApp e por voz e entrega clientes prontos para o time comercial.'),
   ('Social selling', 'Prospecção e engajamento no Instagram, de forma humanizada e contínua.'),
   ('Precificação dinâmica', 'Ajusta o valor de produtos e serviços em tempo real, com base em dados e no comportamento do mercado.'),
   ('Marketing preditivo', 'Cria e testa centenas de anúncios com foco em conversão.')]),
 ('Operações e processos', 'operacoes', [
   ('RPA cognitivo', 'Automatiza tarefas repetitivas lendo e interpretando documentos e e-mails complexos.'),
   ('Suporte nível humano', 'Atende com empatia, memória e contexto, como o seu melhor atendente.'),
   ('Recrutamento', 'Faz a triagem de currículos e conduz as entrevistas iniciais.'),
   ('Análise contratual', 'Lê contratos em PDF e responde dúvidas sobre cláusulas e termos.')]),
 ('Inteligência e decisão', 'decisao', [
   ('Análise preditiva', 'Antecipa churn, demanda de mercado e comportamento do cliente (LTV).'),
   ('Análise de sentimento', 'Monitora a reputação da marca nas redes e analisa emoções em tempo real.'),
   ('BI conversacional', 'Converse com os dados da sua empresa e gere relatórios em linguagem natural.'),
   ('Segurança e fraude', 'Detecta fraudes e comportamentos suspeitos automaticamente.')]),
]
cols = ''
for area, cod, ags in AGENTES:
    cols += '      <div class="ag-col rv"><h3>%s<span class="tag">%02d</span></h3><ul>%s</ul></div>\n' % (area, len(ags), ''.join(
        '<li><a href="#proposta" data-area="%s" data-agente="%s"><b>%s %s</b><span>%s</span></a></li>' % (area, n, n, SETA, d) for n, d in ags))
agentes = r'''<!-- S04 · Serviços: os agentes, por área -->
<section class="sec" id="agentes" aria-labelledby="agT">
  <div class="wrap">
    <div class="cab rv">
      <span class="micro-l">Agentes inteligentes</span>
      <h2 class="h2" id="agT">Da eficiência operacional <span class="tone">à disrupção de mercado.</span></h2>
      <p class="lead">Pontos de partida para cada área da empresa. Escolha um e conte o seu desafio.</p>
    </div>
    <div class="agentes">
''' + cols + r'''    </div>
  </div>
</section>

'''

# diagrama: canais -> agentes -> sistemas (coordenadas num viewBox 600 x 420)
CANAIS = ['WhatsApp', 'Voz', 'E-mail', 'Instagram']
SIST = ['ERP', 'CRM', 'Legado', 'Nuvem']
ys = [90, 170, 250, 330]
nodes = ''
lines = ''
for i, (c, y) in enumerate(zip(CANAIS, ys)):
    nodes += '<g class="nd" data-n="c%d"><rect x="10" y="%d" width="140" height="40" rx="20"/><text x="80" y="%d" text-anchor="middle">%s</text></g>' % (i, y - 20, y + 5, c)
    lines += '<path class="ln" data-n="c%d" pathLength="1" d="M150 %d C 210 %d, 230 210, 262 210"/>' % (i, y, y)
for i, (c, y) in enumerate(zip(SIST, ys)):
    nodes += '<g class="nd" data-n="s%d"><rect x="450" y="%d" width="140" height="40" rx="20"/><text x="520" y="%d" text-anchor="middle">%s</text></g>' % (i, y - 20, y + 5, c)
    lines += '<path class="ln" data-n="s%d" pathLength="1" d="M338 210 C 370 210, 390 %d, 450 %d"/>' % (i, y, y)
diag = ('<svg viewBox="0 0 600 420" role="img" aria-label="Canais (WhatsApp, voz, e-mail e Instagram) ligados aos agentes da Rumo AI, que se conectam ao ERP, ao CRM, a sistemas legados e à nuvem">'
        '<text class="tit" x="80" y="40" text-anchor="middle">Canais</text><text class="tit" x="300" y="40" text-anchor="middle">Agentes</text><text class="tit" x="520" y="40" text-anchor="middle">Seus sistemas</text>'
        + lines + nodes +
        '<g class="hub"><circle class="anel" cx="300" cy="210" r="56"/><circle cx="300" cy="210" r="40"/><text x="300" y="215" text-anchor="middle">Rumo AI</text></g></svg>')

integ = r'''<!-- S10 · Diferenciais: integração aos sistemas e o que diferencia os agentes da Rumo -->
<section class="sec" id="integracao" aria-labelledby="inT">
  <div class="wrap">
    <div class="g12 integ">
      <div class="l rv">
        <span class="micro-l">Integração</span>
        <h2 class="h2" id="inT">Conecta ao que a sua empresa <span class="tone">já usa.</span></h2>
        <p>Seja ERP, CRM, sistema legado ou nuvem, os agentes entram no fluxo que já existe, pelos canais que os seus clientes e a sua equipe já usam.</p>
        <ul class="difl">
          <li><span class="cir">''' + svg(I['code']) + r'''</span><b>Especialistas em software e dados</b><p>Soluções integradas de verdade aos seus sistemas, feitas por quem desenvolve software desde 1997.</p></li>
          <li><span class="cir">''' + svg(I['sliders']) + r'''</span><b>Modelos personalizáveis e treináveis</b><p>Agentes que se adaptam à sua realidade, e não o contrário.</p></li>
          <li><span class="cir">''' + svg(I['shield']) + r'''</span><b>Um ecossistema que é seu</b><p>O agente e os dados ficam com a sua empresa, sem depender de plataformas de terceiros.</p></li>
        </ul>
      </div>
      <div class="diag cd lum" id="diag">''' + diag + r'''</div>
    </div>
  </div>
</section>

'''

ENT = [('mic', 'Áudio'), ('video', 'Vídeo'), ('image', 'Print'), ('file', 'PDF'), ('chat', 'Texto')]
sofi = r'''<!-- S07 · Produtos: a Sófi, agente próprio em operação -->
<section class="sec" id="sofi" aria-labelledby="sfT">
  <div class="wrap">
    <div class="g12 sofi">
      <div class="l rv">
        <span class="micro-l">Em operação</span>
        <h2 class="h2" id="sfT">A Sófi já atende <span class="tone">clientes e o time da Rumo.</span></h2>
        <p>Assistente virtual humanizada e multicanal, com foco em WhatsApp. Interpreta áudios, vídeos, prints, PDFs e mensagens de texto e faz a triagem antes de passar a conversa para um especialista.</p>
        <div class="quem" aria-label="Quem a Sófi atende"><span>Startvet</span><span>SGAE</span><span>PriceFleet</span><span>Genial</span><span>Carbel</span><span>Barigui</span><span>RH e Infraestrutura da Rumo</span></div>
      </div>
      <div class="fluxo-s cd lum" id="fluxoS">
        <div class="fs-col"><span class="tag">Chega</span>''' + ''.join('<span class="fs-in">%s%s</span>' % (svg(I[k]), t) for k, t in ENT) + r'''</div>
        <span class="fs-seta" aria-hidden="true">''' + SETA + r'''</span>
        <div class="fs-meio"><span class="cir">''' + svg(I['bot']) + r'''</span><b>Sófi</b><span class="tag">Triagem</span></div>
        <span class="fs-seta" aria-hidden="true">''' + SETA + r'''</span>
        <div class="fs-meio"><span class="cir" style="background:var(--color-ink-800);color:var(--brand);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14)">''' + svg(I['user']) + r'''</span><b>Especialista</b><span class="tag">Atende</span></div>
      </div>
    </div>
  </div>
</section>

'''

ck = '<span class="ck">' + svg(CHK) + '</span>'
row = lambda t: '<div class="cf-r"><span class="l">' + ck + t + '</span></div>'
ETAPAS = [
 ('Diagnóstico gratuito', 'Você e Rumo', 'Um especialista entende o seu processo e aponta onde um agente gera mais resultado, antes de qualquer contratação.',
  '<div class="cf-hd"><span class="tag">// diagnóstico · exemplo</span><span class="tag">Gratuito</span></div>' + row('Processo mapeado com a sua equipe') + row('Ponto de maior ganho identificado') + row('Agente recomendado para começar')),
 ('MVP do agente', 'Rumo', 'O primeiro agente roda em um recorte do processo, para validar com uso real antes de crescer.',
  '<div class="cf-hd"><span class="tag">// mvp · exemplo</span><span class="tag">Rumo</span></div>' + row('Recorte do processo definido') + row('Agente treinado com os seus dados') + row('Teste com uso real')),
 ('Entrada na operação', 'Rumo', 'O agente passa a trabalhar no fluxo da sua equipe e nos canais que ela já usa.',
  '<div class="cf-hd"><span class="tag">// operação · exemplo</span><span class="tag">Rumo</span></div>' + row('Canal de atendimento conectado') + row('Registros entrando no CRM') + row('Equipe usando no dia a dia')),
 ('Evolução contínua', 'Contínuo', 'O agente evolui junto com o uso, com acompanhamento contínuo da Rumo.',
  '<div class="cf-hd"><span class="tag">// acompanhamento · exemplo</span><span class="tag">Contínuo</span></div>' + row('Uso e resultados monitorados') + row('Ajustes no treinamento') + row('Novas tarefas para o agente')),
]
nav = ''.join('<button class="cf-s" type="button" role="tab" id="cfS%d" aria-controls="cfP%d" aria-selected="%s" tabindex="%s"><span class="n">%02d</span><span>%s</span><span class="tag">%s</span></button>'
              % (i + 1, i + 1, 'true' if i == 0 else 'false', '0' if i == 0 else '-1', i + 1, t, q) for i, (t, q, _, _) in enumerate(ETAPAS))
pans = ''.join('      <div class="cf-p" role="tabpanel" id="cfP%d" aria-labelledby="cfS%d"%s><div class="cf-t"><span class="num">%02d / 04</span><h3 class="h3">%s</h3><p>%s</p></div><div class="cf-v"><div class="cf-card">%s</div></div></div>\n'
               % (i + 1, i + 1, '' if i == 0 else ' hidden', i + 1, t, d, v) for i, (t, _, d, v) in enumerate(ETAPAS))
como = r'''<!-- S05 · Narrativa: como funciona, em quatro etapas interativas -->
<section class="sec" id="como-funciona" aria-labelledby="hwT">
  <div class="wrap">
    <div class="cab rv">
      <span class="micro-l">Como funciona</span>
      <h2 class="h2" id="hwT">Do diagnóstico ao agente <span class="tone">em operação.</span></h2>
      <p class="lead">Quatro etapas, do primeiro recorte ao agente rodando na sua operação. Clique para ver cada uma.</p>
    </div>
    <div class="cf-nav rv" role="tablist" aria-label="Etapas"><span class="cf-linha" aria-hidden="true"><i id="cfLinha"></i></span>''' + nav + r'''</div>
    <div class="cd">
''' + pans + r'''    </div>
  </div>
</section>

'''

FAQ = [
 ('Preciso trocar os meus sistemas?', 'Não. A Rumo conecta a IA a ERPs, CRMs e sistemas legados com uma integração não invasiva, sem reestruturar a infraestrutura e sem parar a operação.'),
 ('Os agentes desta página são prontos?', 'São pontos de partida. Cada agente é construído e treinado sob medida para o processo, os dados e os sistemas da sua empresa.'),
 ('Quais tecnologias de IA vocês usam?', 'Entre outras, n8n, Python, GPT-4, Claude, Gemini, Evolution API, Redis e PostgreSQL. A escolha depende do problema que o agente vai resolver.'),
]
PM = '<span class="pm" aria-hidden="true"><svg class="ico" viewBox="0 0 24 24"><path d="M12 5v14"/><path d="M5 12h14"/></svg></span>'
faq = ('<!-- S13 · Perguntas frequentes -->\n<section class="sec" id="faq" aria-labelledby="fqT">\n  <div class="wrap">\n'
       '    <div class="cab rv"><span class="micro-l">Perguntas frequentes</span><h2 class="h2" id="fqT">Perguntas, <span class="tone">respondidas.</span></h2></div>\n    <div class="faq rv">\n'
       + ''.join('      <div class="qa%s"><h3><button class="qa-q" type="button" aria-expanded="%s" aria-controls="a%d">%s%s</button></h3><div class="qa-a" id="a%d" role="region"><div><p>%s</p></div></div></div>\n'
                 % (' open' if i == 0 else '', 'true' if i == 0 else 'false', i, q, PM, i, a) for i, (q, a) in enumerate(FAQ))
       + '    </div>\n  </div>\n</section>\n\n')

opts_area = ''.join('<option>%s</option>' % a for a, _, _ in AGENTES) + '<option>Ainda não sei</option>'
opts_ag = ''.join('<optgroup label="%s">%s</optgroup>' % (a, ''.join('<option>%s</option>' % n for n, _ in ags)) for a, _, ags in AGENTES)
LOCK = svg('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>')
form = r'''<!-- S11 · Diagnóstico gratuito (CTA final com o formulário de proposta) -->
<section class="sec fim" id="proposta" aria-labelledby="pdT">
  <div class="wrap">
    <div class="cab rv"><span class="micro-l">Proposta de IA</span><h2 class="h1" id="pdT">Vamos construir um agente <span class="tone">para o seu negócio?</span></h2><p class="lead">Seja qual for o desafio, de operação, vendas, atendimento ou decisão, a Rumo desenvolve uma solução de IA sob medida.</p></div>
    <div class="panel cd lit" id="panel">
      <!-- ENVIO POR E-MAIL (P12 do guia): sem servidor no GitHub Pages; o envio abre o e-mail do visitante com o pedido pronto, endereçado a DESTINO (no script). -->
      <form class="form" id="form" novalidate>
        <div class="f"><label for="fArea">Área</label><select id="fArea" name="area"><option value="">Escolha uma área</option>''' + opts_area + r'''</select></div>
        <div class="f" id="fAgBox"><label for="fAg">Agente de interesse <span class="trava" aria-hidden="true">''' + LOCK + r'''</span></label><select id="fAg" name="agente" aria-describedby="hAg"><option value="">Escolha um agente</option>''' + opts_ag + r'''<option>Outro ou mais de um</option></select><span class="hint" id="hAg" hidden>O agente fica para a conversa com o especialista.</span></div>
        <div class="f"><label for="fNome">Nome</label><input id="fNome" name="nome" autocomplete="name" required aria-describedby="eNome"><span class="err" id="eNome" hidden></span></div>
        <div class="f"><label for="fEmp">Empresa</label><input id="fEmp" name="empresa" autocomplete="organization" required aria-describedby="eEmp"><span class="err" id="eEmp" hidden></span></div>
        <div class="f"><label for="fEmail">E-mail corporativo</label><input id="fEmail" name="email" type="email" autocomplete="email" required aria-describedby="eEmail"><span class="err" id="eEmail" hidden></span></div>
        <div class="f"><label for="fTel">Telefone</label><input id="fTel" name="telefone" type="tel" autocomplete="tel"></div>
        <div class="f full"><label for="fMsg">Desafio</label><textarea id="fMsg" name="mensagem" rows="5" placeholder="Conte qual processo você quer automatizar ou o que o seu time precisa"></textarea></div>
        <div class="send"><small>Seus dados servem só para responder a este pedido, conforme a LGPD.</small><button class="btn btn-primary" type="submit">Solicitar proposta ''' + SETA + r'''</button></div>
        <div class="ok" id="ok" hidden role="status"><p class="h4">Seu pedido está pronto no seu e-mail.</p><p>Abrimos o seu programa de e-mail com tudo preenchido. É só enviar, e um especialista da Rumo responde.</p></div>
      </form>
    </div>
    <p class="rv" style="text-align:center;margin-top:32px"><a class="link" href="https://rumoai.io" rel="noopener">Conheça a Rumo AI em rumoai.io ''' + SETA + r'''</a></p>
  </div>
</section>

</main>

<!--RODAPE-->

'''

# ------------------------------------------------------------------ JavaScript
js_base = entre('<script src="https://cdn.jsdelivr.net/npm/lenis', '/* ---------- modelos: o contorno neon')
js_etapas = entre('/* ---------- como funciona: etapas como abas', '/* ---------- perguntas frequentes')
js_faq = entre('/* ---------- perguntas frequentes', '/* ---------- formulário: "Ainda não sei"')
js_form_base = entre('/* ---------- formulário (envio desligado) ---------- */', 'form.addEventListener(\'submit\'')

js = r'''/* ---------- contorno neon que segue o cursor (M20) ---------- */
$$('.lum').forEach(el => {
  const pos = e => { const r = el.getBoundingClientRect(); el.style.setProperty('--mx', (e.clientX - r.left) + 'px'); el.style.setProperty('--my', (e.clientY - r.top) + 'px'); };
  el.addEventListener('pointerenter', () => el.classList.add('hov'));
  el.addEventListener('pointermove', e => { el.classList.add('luz'); pos(e); });
  el.addEventListener('pointerleave', () => el.classList.remove('luz', 'hov'));
});

/* ---------- hero: rede de partículas (padrão 05): flutuação, pulsos nas rotas, atração do cursor, pausa fora da tela ---------- */
(function rede(){
  const cv = $('#rede'); if (!cv) return;
  const ctx = cv.getContext('2d'), hero = $('#hero');
  const HUBS = [['erp', .58, .16], ['crm', .88, .2], ['whatsapp', .9, .52], ['voz', .62, .86], ['e-mail', .86, .86], ['legado', .5, .5], ['nuvem', .76, .06], ['dados', .7, .62], ['bi', .45, .9]];
  const ROTAS = [[0, 6], [6, 1], [1, 2], [2, 4], [4, 3], [3, 8], [8, 5], [5, 0], [5, 7], [7, 2], [7, 4], [0, 7]];
  let W = 0, H = 0, nos = [], arestas = [], pulsos = [], ultimo = 0, rodando = true, mouse = { x: -9999, y: -9999 };
  let semente = 11; const rnd = () => (semente = (semente * 16807) % 2147483647) / 2147483647;
  function montar(){
    semente = 11; const r = cv.getBoundingClientRect(); W = r.width; H = r.height;
    const dpr = Math.min(1.5, devicePixelRatio || 1); cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    nos = HUBS.map(h => ({ x: h[1] * W, y: h[2] * H, hub: true, nome: h[0], ph: rnd() * 6.28, amp: 6 + rnd() * 8 }));
    const n = Math.round(W * H / 5200);
    for (let k = 0; k < n; k++) { const x = rnd() * W, y = rnd() * H; if (x < W * .42 && rnd() < .8) continue; nos.push({ x, y, hub: false, a: .2 + rnd() * .4, ph: rnd() * 6.28, amp: 6 + rnd() * 8 }); }
    arestas = [];
    for (let i = HUBS.length; i < nos.length; i++) {
      const d = []; for (let j = 0; j < nos.length; j++) if (j !== i) d.push([(nos[i].x - nos[j].x) ** 2 + (nos[i].y - nos[j].y) ** 2, j]);
      d.sort((p, q) => p[0] - q[0]); for (let k = 0; k < 2; k++) if (d[k][0] < 160 * 160) arestas.push([i, d[k][1], 0]);
    }
    ROTAS.forEach(([p, q]) => arestas.push([p, q, 1]));
  }
  function pos(n, t){
    let x = n.x + Math.sin(t * .00035 + n.ph) * n.amp * .6, y = n.y + Math.cos(t * .00028 + n.ph) * n.amp * .6;
    const dx = mouse.x - x, dy = mouse.y - y, d = Math.hypot(dx, dy);
    if (d < 140 && d > .1) { const f = (1 - d / 140) * 14; x += dx / d * f; y += dy / d * f; }
    return [x, y];
  }
  function quadro(t){
    ctx.clearRect(0, 0, W, H);
    const P = nos.map(n => pos(n, reduce ? 0 : t));
    for (const [i, j, k] of arestas) {
      const a = P[i], b = P[j], perto = Math.max(0, 1 - Math.hypot(mouse.x - (a[0] + b[0]) / 2, mouse.y - (a[1] + b[1]) / 2) / 220);
      ctx.strokeStyle = k ? 'rgba(0,172,229,' + (.24 + perto * .3) + ')' : 'rgba(127,216,245,' + (.07 + perto * .2) + ')';
      ctx.lineWidth = k ? 1 : .7; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
    }
    if (!reduce) {
      if (t - ultimo > 4000 / ROTAS.length) { ultimo = t; const e = arestas.filter(x => x[2] === 1), p = e[Math.floor(Math.random() * e.length)]; pulsos.push({ e: Math.random() < .5 ? p : [p[1], p[0]], t0: t, dur: 1600 + Math.random() * 900 }); }
      pulsos = pulsos.filter(p => t - p.t0 < p.dur);
      for (const p of pulsos) {
        const u = (t - p.t0) / p.dur, a = P[p.e[0]], b = P[p.e[1]], x = a[0] + (b[0] - a[0]) * u, y = a[1] + (b[1] - a[1]) * u, tl = Math.max(0, u - .18);
        const g = ctx.createLinearGradient(a[0] + (b[0] - a[0]) * tl, a[1] + (b[1] - a[1]) * tl, x, y); g.addColorStop(0, 'rgba(0,90,120,0)'); g.addColorStop(1, 'rgba(191,239,255,.95)');
        ctx.strokeStyle = g; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(a[0] + (b[0] - a[0]) * tl, a[1] + (b[1] - a[1]) * tl); ctx.lineTo(x, y); ctx.stroke();
        ctx.fillStyle = '#F2FBFF'; ctx.beginPath(); ctx.arc(x, y, 1.8, 0, 6.283); ctx.fill();
      }
    }
    for (let i = HUBS.length; i < nos.length; i++) { const [x, y] = P[i], perto = Math.max(0, 1 - Math.hypot(mouse.x - x, mouse.y - y) / 160); ctx.fillStyle = 'rgba(198,232,244,' + Math.min(.9, nos[i].a + perto * .4) + ')'; ctx.beginPath(); ctx.arc(x, y, 1.3, 0, 6.283); ctx.fill(); }
    ctx.font = '500 11px "Geist Mono", ui-monospace, monospace';
    for (let i = 0; i < HUBS.length; i++) {
      const [x, y] = P[i], perto = Math.max(0, 1 - Math.hypot(mouse.x - x, mouse.y - y) / 160);
      ctx.fillStyle = 'rgba(5,5,5,.9)'; ctx.strokeStyle = 'rgba(0,172,229,' + (.5 + perto * .5) + ')'; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.arc(x, y, 5, 0, 6.283); ctx.fill(); ctx.stroke();
      ctx.fillStyle = 'rgba(255,255,255,' + (.45 + perto * .45) + ')'; ctx.fillText(nos[i].nome.toUpperCase(), x + 11, y + 4);
    }
  }
  const laco = t => { if (rodando) quadro(t); requestAnimationFrame(laco); };
  montar(); addEventListener('resize', montar);
  if (reduce) { quadro(0); return; }
  hero.addEventListener('pointermove', e => { const r = cv.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; });
  hero.addEventListener('pointerleave', () => { mouse.x = mouse.y = -9999; });
  if ('IntersectionObserver' in window) new IntersectionObserver(es => { rodando = es[0].isIntersecting; }).observe(hero);
  requestAnimationFrame(laco);
})();

/* ---------- hero: a conversa do console digita uma vez (M11); "Repetir" reinicia ---------- */
(function conversa(){
  const ms = $$('#msgs .msg'), rep = $('#consRep'); if (!ms.length) return;
  let fila = [];
  const limpar = () => { fila.forEach(clearTimeout); fila = []; ms.forEach(m => { m.classList.remove('on'); if (m.dataset.t) m.textContent = ''; }); };
  const tudo = () => { ms.forEach(m => { if (m.dataset.t) m.textContent = m.dataset.t; m.classList.add('on'); }); };
  const tocar = () => {
    limpar(); rep.hidden = true; let t = 400;
    ms.forEach(m => {
      const txt = m.dataset.t, cli = m.classList.contains('cli');
      fila.push(setTimeout(() => m.classList.add('on'), t));
      if (txt && !cli) {
        const car = document.createElement('i'); car.className = 'car';
        for (let k = 1; k <= txt.length; k++) fila.push(setTimeout(() => { m.textContent = txt.slice(0, k); if (k < txt.length) m.appendChild(car); }, t + 200 + k * 28));
        t += 200 + txt.length * 28 + 700;
      } else { if (txt) m.textContent = txt; t += 900; }
    });
    fila.push(setTimeout(() => { rep.hidden = false; }, t));
  };
  rep.addEventListener('click', tocar);
  if (reduce || !('IntersectionObserver' in window)) { tudo(); return; }
  const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { io.disconnect(); tocar(); } }, { threshold: .4 });
  io.observe($('#cons'));
})();

/* ---------- integração: as linhas desenham ao entrar na tela; o cursor num nó acende o caminho até os agentes ---------- */
(function diagrama(){
  const d = $('#diag'); if (!d) return;
  if (reduce || !('IntersectionObserver' in window)) d.classList.add('on');
  else { const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { io.disconnect(); d.classList.add('on'); } }, { threshold: .4 }); io.observe(d); }
  $$('.nd', d).forEach(n => {
    const ln = $('.ln[data-n="' + n.dataset.n + '"]', d);
    n.addEventListener('pointerenter', () => { n.classList.add('acesa'); ln.classList.add('acesa'); });
    n.addEventListener('pointerleave', () => { n.classList.remove('acesa'); ln.classList.remove('acesa'); });
  });
})();

/* ---------- Sófi: as entradas acendem quando o fluxo entra na tela ---------- */
(function sofi(){
  const f = $('#fluxoS'); if (!f) return;
  $$('.fs-in', f).forEach((el, i) => el.style.transitionDelay = (i * 120) + 'ms');
  if (reduce || !('IntersectionObserver' in window)) { f.classList.add('on'); return; }
  const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { io.disconnect(); f.classList.add('on'); } }, { threshold: .4 });
  io.observe(f);
})();

/* ---------- agentes: o clique leva ao formulário com a área e o agente já marcados ---------- */
$$('.ag-col a[data-agente]').forEach(a => a.addEventListener('click', () => {
  const ar = $('#fArea'), ag = $('#fAg');
  ar.value = a.dataset.area; ar.dispatchEvent(new Event('change'));
  ag.value = a.dataset.agente;
}));

/* ---------- formulário: "Ainda não sei" na área trava o agente ---------- */
(function trava(){
  const area = $('#fArea'), ag = $('#fAg'), box = $('#fAgBox'), dica = $('#hAg');
  const aplicar = () => { const t = area.value === 'Ainda não sei'; ag.disabled = t; if (t) ag.value = ''; box.classList.toggle('travado', t); dica.hidden = !t; };
  area.addEventListener('change', aplicar); aplicar();
})();

'''

js_submit = r'''form.addEventListener('submit', e => {
  e.preventDefault();
  const ok = regras.map(([id, eid, f, msg]) => checar(id, eid, f(), msg));
  const primeiro = regras.find((r, i) => !ok[i]);
  if (primeiro) { $(primeiro[0]).focus(); return; }
  // envio pelo e-mail do visitante: monta o pedido e abre o programa de e-mail
  const DESTINO = 'comercial@rumosolucoes.com';
  const NL = String.fromCharCode(10);
  const val = id => ($(id).value || '').trim();
  const linhas = [['Área', val('#fArea')], ['Agente', $('#fAg').disabled ? 'A definir na conversa' : val('#fAg')], ['Nome', val('#fNome')], ['Empresa', val('#fEmp')], ['E-mail', val('#fEmail')], ['Telefone', val('#fTel')]]
    .filter(([, v]) => v).map(([k, v]) => k + ': ' + v);
  const msg = val('#fMsg');
  const corpo = linhas.join(NL) + (msg ? NL + NL + 'Desafio:' + NL + msg : '');
  location.href = 'mailto:' + DESTINO + '?subject=' + encodeURIComponent('Proposta de IA · ' + val('#fEmp')) + '&body=' + encodeURIComponent(corpo);
  [...form.children].forEach(c => { if (c.id !== 'ok') c.hidden = true; });
  $('#ok').hidden = false;
});
})();
</script>
</body></html>
'''

saida = (head + comum + contorno + hero_base + css + etapas_faq_form + resp + hero + agentes + integ + sofi + como + faq + form
         + js_base + js + js_etapas + js_faq + js_form_base.replace('/* ---------- formulário (envio desligado) ---------- */', '/* ---------- formulário (envio pelo e-mail do visitante) ---------- */') + js_submit)
io.open(os.path.join(aqui, 'modelo.html'), 'w', encoding='utf-8').write(saida)
print('ok', len(saida))
