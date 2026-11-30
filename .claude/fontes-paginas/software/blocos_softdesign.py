# Softwares e Aplicativos: blocagem da home da softdesign.com.br abaixo do hero (esboço aprovado em 2026-11-29),
# no preto da Rumo e com fatos da base (rumo.md 1.2, 5.2, 6, 11, 13, 16.3). Substitui a blocagem do Badaró.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'blocos_softdesign' not in s, 'já aplicado'

bloco = r'''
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
'''
a = "T = T[:i] + '\\n\\n' + hero + necessidade + pontes + modelos + tecs2 + faq2 + cta + T[j:]"
assert s.count(a) == 1, 'composição'
s = s.replace(a, a.replace('hero + necessidade + pontes + modelos + tecs2 + faq2 + cta', 'hero + sd_dec + sd_num + sd_serv + sd_como + sd_faixa + sd_cli + sd_cred + sd_pq + faq2 + cta'))
h = "\ni = T.index('<main id=\"top\">') + len('<main id=\"top\">'); j = T.index('</main>')\nT = T[:i] + '\\n\\n' + hero + sd_dec"
assert s.count(h) == 1, 'ponto do bloco'
s = s.replace(h, bloco + h)

css = r'''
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
.sd-pq-b .pd{width:100%}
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
b = "T = troca(T, '</style></head>', css + '</style></head>')"
assert s.count(b) == 1
s = s.replace(b, "css += r'''" + css + "'''\n" + b)

js = r'''/* ---------- serviços em abas (referência SoftDesign) ---------- */
(function abasServicos(){
  const ts = $$('.sd-tab'); if (!ts.length) return;
  const ir = (t, foco) => { ts.forEach(x => { const on = x === t; x.setAttribute('aria-selected', on ? 'true' : 'false'); x.tabIndex = on ? 0 : -1; const pn = $('#' + x.getAttribute('aria-controls')); pn.hidden = !on; if (on) { pn.classList.remove('in'); void pn.offsetWidth; pn.classList.add('in'); } }); if (foco) t.focus(); };
  ts.forEach((t, i) => { t.addEventListener('click', () => ir(t)); t.addEventListener('keydown', e => { const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { e.preventDefault(); ir(ts[(i + d + ts.length) % ts.length], true); } }); });
})();

/* ---------- hero: a foto revela o código sob o cursor ---------- */'''
a = '/* ---------- hero: a foto revela o código sob o cursor ---------- */'
assert s.count(a) == 1
s = s.replace(a, js)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
