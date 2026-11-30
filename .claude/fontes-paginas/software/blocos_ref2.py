# Softwares e Aplicativos: blocagem depois do hero pela referência do usuário (imagem 12):
#  1) serviços: título e botão à esquerda, grade de cards à direita, um em destaque (borda neon girando, levemente inclinado);
#  2) processo: título central e etapas numeradas numa linha horizontal.
# Saem a tela do sistema com as plataformas, o bento e as tecnologias flutuando. Aplica no montar.py (uma vez).
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'blocos_ref2' not in s, 'já aplicado'

bloco = r'''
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
'''
a = "\ni = T.index('<main id=\"top\">') + len('<main id=\"top\">'); j = T.index('</main>')\nT = T[:i] + '\\n\\n' + hero + stack + tela + servicos + tecs + processo + cta + T[j:]"
assert s.count(a) == 1, 'ponto de montagem'
s = s.replace(a, bloco + a.replace('hero + stack + tela + servicos + tecs + processo + cta', 'hero + stack + servicos2 + processo2 + cta'))

css = r'''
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
'''
a = '\n/* 1b · stack que sustentamos'
assert s.count(a) == 1
s = s.replace(a, css + a)

js = r'''/* ---------- serviços: o destaque (borda girando e leve inclinação) passa para o card sob o cursor ---------- */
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

/* ---------- hero: a foto revela o código sob o cursor ---------- */'''
a = '/* ---------- hero: a foto revela o código sob o cursor ---------- */'
assert s.count(a) == 1
s = s.replace(a, js)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
