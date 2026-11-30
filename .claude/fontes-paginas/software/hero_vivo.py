# Hero de Softwares e Aplicativos: impacto visual sem mexer na diagramação da capa do usuário (2026-11-27).
#  1) código vivo: linhas digitadas sozinhas, em baixa opacidade, no vazio acima e abaixo do texto (colunas 6 a 12);
#  2) cards flutuantes de UI sobre a foto, fora do rosto, com leve parallax no cursor.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'rh-viva' not in s, 'já aplicado'

def troca(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)

CHKV = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
html = ('  <div class="rh-viva" aria-hidden="true"><div class="wrap"><pre class="cv cv-top" id="cvTop"></pre><pre class="cv cv-bot" id="cvBot"></pre></div></div>\n'
        '  <div class="rh-cards" id="rhCards" aria-hidden="true">'
        '<div class="uc uc-int" data-f="14"><span class="uc-ic">' + CHKV + '</span><div><b>ERP ⇄ CRM</b><small>Sincronizado agora</small></div></div>'
        '<div class="uc uc-dep" data-f="22"><div class="uc-t"><i></i>Deploy concluído</div><small>api-pedidos · v2.4.0</small><span class="uc-br"><i></i></span></div>'
        '<div class="uc uc-dash" data-f="18"><small>Pedidos hoje</small><b>1.284 <em>+12%</em></b><span class="uc-bars"><i style="height:40%"></i><i style="height:58%"></i><i style="height:46%"></i><i style="height:72%"></i><i style="height:64%"></i><i style="height:88%"></i></span></div>'
        '</div>\n')
# entra logo depois da foto, antes do bloco de texto
troca('  </div>\n  <div class="wrap">\n    <div class="rh-tx">', '  </div>\n' + html + '  <div class="wrap">\n    <div class="rh-tx">')

css = r'''
/* hero: código vivo nos vazios e cards flutuantes de UI (2026-11-27) */
.rh-viva{position:absolute;inset:0;z-index:1;pointer-events:none}
.rh-viva .wrap{height:100%;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;grid-template-rows:auto 1fr auto}
.cv{margin:0;font-family:var(--font-mono);font-size:var(--text-caption);line-height:1.8;color:var(--color-light-near);opacity:.28;white-space:pre;overflow:hidden;min-height:5.4em}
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
.uc-dash{left:31%;top:70%;flex-direction:column;align-items:flex-start;gap:4px;min-width:170px}
.uc-dash b{font-size:var(--text-h4)}
.uc-dash em{font-style:normal;font-size:var(--text-mono-micro);color:var(--color-neon-green)}
.uc-bars{display:flex;align-items:flex-end;gap:5px;height:34px;width:100%;margin-top:4px}
.uc-bars i{flex:1;border-radius:var(--radius-xs) var(--radius-xs) 0 0;background:linear-gradient(180deg,var(--color-light-near),var(--brand))}
@media (max-width:1100px){.rh-cards{display:none}}
@media (max-width:960px){.rh-viva{display:none}}
'''
b = "T = troca(T, '</style></head>', css + '</style></head>')"
assert s.count(b) == 1
s = s.replace(b, "css += r'''" + css + "'''\n" + b)

js = r'''/* ---------- hero: código digitado sozinho nos vazios (pausa fora da tela) e cards de UI com parallax ---------- */
(function heroVivo(){
  const top = $('#cvTop'), bot = $('#cvBot'), hero = $('#hero'); if (!top || !hero) return;
  const A = [
    ['const pedido = await api.pedidos.criar(dados);', 'await erp.sincronizar(pedido.id);', 'await crm.oportunidades.atualizar({ id, etapa: "proposta" });'],
    ['public async Task<Cliente> ObterAsync(int id) {', '    return await _repositorio.BuscarAsync(id);', '}'],
    ['SELECT cliente, SUM(valor) FROM pedidos', 'WHERE data >= CURRENT_DATE - 30', 'GROUP BY cliente ORDER BY 2 DESC;']];
  const B = [
    ['$ git commit -m "feat(app): checkout em um toque"', '$ kubectl rollout status deploy/api-pedidos', 'deployment "api-pedidos" successfully rolled out'],
    ['$ terraform apply -var="ambiente=producao"', 'Apply complete! Resources: 3 added, 1 changed.', '$ npm run test -- --coverage'],
    ['PERFORM CALCULA-TOTAL UNTIL FIM-ARQUIVO.', 'MOVE WS-TOTAL TO SAIDA-TOTAL.', '// migrado para .NET: PedidoService.CalcularTotal()']];
  const pronto = (el, ls) => { el.textContent = ls.join('\n'); };
  if (reduce) { pronto(top, A[0]); pronto(bot, B[0]); }
  else {
    let vis = true;
    if ('IntersectionObserver' in window) new IntersectionObserver(es => { vis = es[0].isIntersecting; }).observe(hero);
    const dorme = ms => new Promise(r => setTimeout(r, ms));
    const espera = async ms => { let t = 0; while (t < ms) { while (!vis) await dorme(250); const d = Math.min(60, ms - t); await dorme(d); t += d; } };
    const digitar = async (el, blocos) => {
      for (let k = 0; ; k = (k + 1) % blocos.length) {
        const ls = blocos[k]; let feito = '';
        for (let i = 0; i < ls.length; i++) {
          for (let j = 1; j <= ls[i].length; j++) { el.innerHTML = ''; el.append(feito + ls[i].slice(0, j)); const c = document.createElement('span'); c.className = 'car'; el.append(c); await espera(32); }
          feito += ls[i] + '\n'; await espera(260);
        }
        await espera(2600); el.textContent = ''; await espera(400);
      }
    };
    digitar(top, A); setTimeout(() => digitar(bot, B), 1400);
  }
  const cs = $$('.uc'); if (!cs.length) return;
  setTimeout(() => hero.classList.add('uc-on'), reduce ? 0 : 900);
  if (reduce || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  hero.addEventListener('pointermove', e => { const r = hero.getBoundingClientRect(), dx = (e.clientX - r.left) / r.width - .5, dy = (e.clientY - r.top) / r.height - .5; cs.forEach(c => { const f = +c.dataset.f; c.style.transform = 'translate(' + (dx * f).toFixed(1) + 'px,' + (dy * f).toFixed(1) + 'px)'; }); });
  hero.addEventListener('pointerleave', () => cs.forEach(c => { c.style.transform = ''; }));
})();

/* ---------- hero: a foto revela o código sob o cursor ---------- */'''
troca('/* ---------- hero: a foto revela o código sob o cursor ---------- */', js)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
