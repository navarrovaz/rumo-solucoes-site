# Softwares e Aplicativos: hero na estrutura de wild-hours-611915.framer.app, espelhado (foto à esquerda, texto à direita).
# A foto revela código sob o cursor; "Ver código" mostra tudo. Aplica no montar.py (uma vez).
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'class="rh"' not in s, 'já aplicado'

i = s.index('# ------------------------------------------------------------------ 1 · hero centralizado')
j = s.index('# ------------------------------------------------------------------ 2 · tela grande')
novo = r'''# ------------------------------------------------------------------ 1 · hero (referência wild-hours): foto à esquerda que revela código sob o cursor, texto à direita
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
    <img src="../../assets/softwares/hero.webp" width="1920" height="1080" alt="Desenvolvedor da Rumo diante de um monitor com código" fetchpriority="high">
    <pre class="rh-cod" id="rhCod" aria-hidden="true">""" + codigo.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;') + r"""</pre>
    <span class="rh-dica" aria-hidden="true">Passe o cursor sobre a foto para ver o código</span>
  </div>
  <button class="rh-chip" type="button" id="rhChip" aria-pressed="false"><span>{ }</span>Ver código</button>
  <div class="rh-commit" aria-hidden="true"><div class="l1"><i></i>main<span>rumo/gestao-pedidos</span></div><b>feat(pedidos): migra o módulo COBOL para .NET</b><small>+1.212 −3.048 · integrado há 3 dias</small></div>
  <div class="wrap">
    <div class="rh-tx">
      <span class="rh-olho rv"><i>//</i> Softwares e aplicativos · .NET, React, COBOL</span>
      <h1 class="h1 rh-h1 rv" id="thT">Soluções sob medida, aplicativos, remodelagens robustas e <span class="ac">integrações inteligentes.</span></h1>
      <p class="lead rv">Criamos, remodelamos e conectamos soluções digitais com foco em performance, escalabilidade e experiência, seja no desktop, mobile ou em ambientes críticos.</p>
      <div class="rh-acts rv"><a class="btn btn-primary lg btn-luz" href="#contato">Solicitar proposta """ + SETA + r"""</a><a class="btn btn-secondary lg" href="mailto:comercial@rumosolucoes.com?subject=Softwares%20e%20aplicativos">Fale com um especialista</a></div>
      <div class="rh-num rv">""" + nums + r"""</div>
    </div>
  </div>
</section>

"""

'''
s = s[:i] + novo + s[j:]

css = r'''
/* 1 · hero (referência wild-hours, espelhada): foto à esquerda, texto à direita */
.rh{position:relative;min-height:max(800px,100vh);display:flex;align-items:center;padding:140px 0 72px;overflow:hidden}
.rh-foto{position:absolute;left:0;top:0;bottom:0;width:72%}
.rh-foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:0 40%}
.rh-foto::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(5,5,5,0) 42%,rgba(5,5,5,.55) 70%,var(--bg) 100%),linear-gradient(180deg,rgba(5,5,5,.55) 0%,rgba(5,5,5,0) 22%,rgba(5,5,5,0) 70%,var(--bg) 100%)}
.rh-cod{position:absolute;inset:0;margin:0;padding:96px 0 0 32px;overflow:hidden;font-family:var(--font-mono);font-size:var(--text-mono-micro);line-height:1.75;white-space:pre;color:var(--color-light-near);background:rgba(5,5,5,.6);opacity:0;-webkit-mask-image:radial-gradient(circle 200px at var(--mx) var(--my),#000 0%,rgba(0,0,0,.55) 45%,transparent 72%);mask-image:radial-gradient(circle 200px at var(--mx) var(--my),#000 0%,rgba(0,0,0,.55) 45%,transparent 72%);transition:opacity var(--dur-base) var(--ease-out);pointer-events:none;z-index:1}
.rh-cod.on{opacity:1}
.rh.tudo .rh-cod{opacity:.85;-webkit-mask-image:linear-gradient(90deg,#000 55%,transparent 95%);mask-image:linear-gradient(90deg,#000 55%,transparent 95%)}
.rh-dica{position:absolute;left:max(24px,calc((100vw - 1440px) / 2 + 80px));bottom:32px;z-index:2;font-family:var(--font-mono);font-size:var(--text-mono-micro);color:var(--fg-subtle)}
.rh-chip{position:absolute;left:44%;top:150px;z-index:3;display:inline-flex;align-items:center;gap:10px;height:40px;padding:0 14px 0 6px;border:0;border-radius:var(--radius-md);background:rgba(5,5,5,.7);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);color:var(--fg);font-family:var(--font-mono);font-size:var(--text-caption);cursor:pointer;transition:box-shadow var(--dur-fast)}
.rh-chip span{display:grid;place-items:center;width:28px;height:28px;border-radius:var(--radius-sm);background:var(--brand);color:var(--on-brand);font-weight:600}
.rh-chip:hover,.rh-chip[aria-pressed="true"]{box-shadow:inset 0 0 0 1px rgba(0,172,229,.7)}
.rh-chip:focus-visible{outline:0;box-shadow:0 0 0 3px rgba(0,172,229,.45)}
.rh-commit{position:absolute;left:24%;top:62%;z-index:3;display:flex;flex-direction:column;gap:8px;width:330px;padding:16px 18px;border-radius:var(--radius-lg);background:rgba(5,5,5,.78);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1),0 24px 48px -20px rgba(0,0,0,.9);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);font-family:var(--font-mono)}
.rh-commit .l1{display:flex;align-items:center;gap:8px;font-size:var(--text-mono-micro);color:var(--fg)}
.rh-commit .l1 i{width:7px;height:7px;border-radius:50%;background:var(--color-neon-green)}
.rh-commit .l1 span{margin-left:auto;color:var(--fg-subtle)}
.rh-commit b{font-weight:500;font-size:var(--text-small);line-height:1.4}
.rh-commit small{font-size:var(--text-mono-micro);color:var(--fg-subtle)}
.rh .wrap{position:relative;z-index:2;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;pointer-events:none}
.rh-tx{grid-column:7/13;display:flex;flex-direction:column;align-items:flex-start;gap:24px;pointer-events:auto}
.rh-olho{font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);color:var(--fg-muted)}
.rh-olho i{font-style:normal;color:var(--brand)}
.rh-h1{text-wrap:balance}
.rh-h1 .ac{color:var(--brand-text)}
.rh-tx .lead{max-width:540px;color:var(--fg-muted)}
.rh-acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:4px}
.rh-num{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;width:100%;margin-top:24px;padding-top:28px;border-top:1px solid var(--border)}
.rh-num div{display:flex;flex-direction:column;gap:6px}
.rh-num b{font-size:var(--text-h2);font-weight:500;line-height:1}
.rh-num span{font-family:var(--font-mono);font-size:var(--text-mono-micro);color:var(--fg-subtle)}
@media (max-width:1100px){.rh-chip,.rh-commit{display:none}.rh-tx{grid-column:6/13}}
@media (max-width:960px){
  .rh{display:block;min-height:0;padding:72px 0 48px}
  .rh-foto{position:relative;width:100%;height:auto;aspect-ratio:4/3}
  .rh-foto img{object-position:15% 40%}
  .rh-foto::after{background:linear-gradient(180deg,rgba(5,5,5,.4) 0%,rgba(5,5,5,0) 25%,rgba(5,5,5,0) 55%,var(--bg) 100%)}
  .rh-cod,.rh-dica{display:none}
  .rh .wrap{margin-top:-48px}.rh-tx{grid-column:1/-1}
}
@media (max-width:640px){.rh-num{gap:12px}.rh-num b{font-size:var(--text-h3)}.rh-acts{flex-direction:column;align-items:stretch;width:100%}.rh-acts .btn{justify-content:center}}
'''
a = '\n@media (max-width:1100px){\n  .vi-palco'
assert s.count(a) == 1
s = s.replace(a, css + a)

js = r'''/* ---------- hero: a foto revela o código sob o cursor; "Ver código" mostra tudo ---------- */
(function heroCodigo(){
  const sec = $('#hero'), foto = $('#rhFoto'), cod = $('#rhCod'), chip = $('#rhChip'); if (!sec || !cod) return;
  chip.addEventListener('click', () => { const on = !sec.classList.contains('tudo'); sec.classList.toggle('tudo', on); chip.setAttribute('aria-pressed', on ? 'true' : 'false'); });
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

/* ---------- hero: os três cards acompanham o cursor com uma leve inclinação ---------- */'''
a = '/* ---------- hero: os três cards acompanham o cursor com uma leve inclinação ---------- */'
assert s.count(a) == 1
s = s.replace(a, js)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
