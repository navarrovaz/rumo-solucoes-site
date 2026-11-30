# Softwares e Aplicativos: blocagem do badaroexperience.com/servicos/tech-experience a partir de "Qual é a necessidade",
# com o conteúdo da base da Rumo (rumo.md 5.1 a 5.6 e a página antiga). Esboço aprovado em 2026-11-26.
# Hero ganha os logos de clientes autorizados; a faixa de stack sai de baixo do hero. Aplica no montar.py (uma vez).
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'secoes_badaro' not in s, 'já aplicado'

# ---------------- hero: logos de clientes abaixo dos botões
a = '<div class="rh-acts rv"><a class="btn btn-primary lg btn-luz" href="#contato">Solicitar proposta """ + SETA + r"""</a><a class="btn btn-secondary lg" href="mailto:comercial@rumosolucoes.com?subject=Softwares%20e%20aplicativos">Fale com um especialista</a></div>'
assert s.count(a) == 1, 'botões do hero'
s = s.replace(a, a + '\n      <div class="rh-cli rv"><span>Empresas que confiam na Rumo</span><div class="rh-logos">""" + CLIENTES + r"""</div></div>')

bloco = r'''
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
'''
a = "\ni = T.index('<main id=\"top\">') + len('<main id=\"top\">'); j = T.index('</main>')\nT = T[:i] + '\\n\\n' + hero + stack + servicos2 + processo2 + cta + T[j:]"
assert s.count(a) == 1, 'ponto de montagem'
# o bloco precisa existir antes do hero (CLIENTES é usado nele): entra antes do hero
h = '# ------------------------------------------------------------------ 1 · hero (referência wild-hours)'
assert s.count(h) == 1
s = s.replace(h, bloco + '\n' + h)
s = s.replace(a, a.replace('hero + stack + servicos2 + processo2 + cta', 'hero + necessidade + pontes + modelos + tecs2 + faq2 + cta'))

css = r'''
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
'''
a = '\n/* 1b · stack que sustentamos'
assert s.count(a) == 1
s = s.replace(a, css + a)

js = r'''/* ---------- necessidade: a aba da etapa visível fica marcada ---------- */
(function abasNecessidade(){
  const as = $$('.nec-bar nav a'); if (!as.length || !('IntersectionObserver' in window)) return;
  const marcar = id => as.forEach(a => a.classList.toggle('on', a.dataset.e === id));
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) marcar(e.target.id); }), { rootMargin: '-45% 0px -50% 0px' });
  as.forEach(a => { const el = document.getElementById(a.dataset.e); if (el) io.observe(el); });
})();

/* ---------- hero: a foto revela o código sob o cursor ---------- */'''
a = '/* ---------- hero: a foto revela o código sob o cursor ---------- */'
assert s.count(a) == 1
s = s.replace(a, js)
s = s.replace('# secoes_badaro marcador', '')
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
