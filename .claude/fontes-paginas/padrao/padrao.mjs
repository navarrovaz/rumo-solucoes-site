// Padrão do site (2026-12-13, design system v0.8.36, E72): elementos iguais em todas as páginas.
//   · Fundo no preto da Home (data-fundo="preto-puro", E55).
//   · Títulos h1 e h2 como na Home: degradê cinza (heading-gradient) intercalado com o azul da marca (brand-text).
//   · Última seção com o card da página de IA (ampulheta de pixels por trás e grade de pontos que segue o cursor),
//     menos na Terceirização, que mantém o formulário.
//   · Top headline no modelo da página de IA (.micro-l): bolinha azul e texto mono em caixa alta, sem caixa em volta.
// Os botões de CTA (luz da borda em loop) e a top headline em pílula também entraram na E72, mas o usuário pediu
// para desfazer os dois no mesmo dia; os botões voltaram a ser os de cada página.
// Usado por home-v2/montar.mjs e infraestrutura/gerar.mjs, e direto nas páginas de IA, Softwares e Terceirização:
//   node .claude/fontes-paginas/padrao/padrao.mjs <raiz>
// O resultado é idempotente: rodar de novo não duplica nada.
import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const SETA = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>';
const MAIL = 'mailto:comercial@rumosolucoes.com?subject=';

// textos do card final de cada página (os títulos, textos e botões que cada página já tinha)
const CTA = {
  home: {
    id: 'cta', hid: 'ctaT', olho: 'Vamos conversar',
    titulo: 'Não estamos presentes<br>apenas na entrega.<br><span class="ac">Estamos presentes na continuidade.</span>',
    texto: 'Conversamos com você, mapeamos prioridades e mostramos o caminho mais seguro para estruturar ou escalar a sua operação.',
    primario: ['Agendar diagnóstico gratuito', 'contato/'], secundario: ['Falar com um especialista', 'contato/'],
  },
  infra: {
    id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
    titulo: 'Comece por um <span class="ac">diagnóstico gratuito.</span>',
    texto: 'Um especialista avalia a sua infraestrutura e indica o que precisa de atenção, sem custo e sem compromisso.',
    primario: ['Solicitar diagnóstico gratuito', MAIL + 'Diagn%C3%B3stico%20de%20infraestrutura'], secundario: ['Falar com um especialista', MAIL + 'Conversa%20sobre%20infraestrutura'],
  },
  software: {
    id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
    titulo: 'Pronto para tirar o seu projeto <span class="ac">do papel?</span>',
    texto: 'Conte o que você precisa. Antes da proposta, um especialista da Rumo faz um diagnóstico gratuito do seu projeto.',
    primario: ['Solicitar proposta', MAIL + 'Proposta%20de%20software%20ou%20aplicativo'], secundario: ['Fale com um especialista', MAIL + 'Softwares%20e%20aplicativos'],
  },
  pricefleet: {
    id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
    titulo: 'Precifique cada contrato <span class="ac">com margem garantida.</span>',
    texto: 'Agende uma demonstração e veja como o PriceFleet calcula uma proposta, do valor residual do veículo à aprovação da margem.',
    primario: ['Solicitar demonstração', MAIL + 'Demonstra%C3%A7%C3%A3o%20do%20PriceFleet'], secundario: ['Conhecer o site do PriceFleet', 'https://pricefleet.com.br'],
  },
  sgae: {
    id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
    titulo: 'Leve o SGAE <span class="ac">para a sua autarquia.</span>',
    texto: 'Agende uma demonstração e veja, com um especialista da Rumo, como o sistema funciona na rotina de uma autarquia ou concessionária de saneamento.',
    primario: ['Solicitar demonstração', MAIL + 'Demonstra%C3%A7%C3%A3o%20do%20SGAE'], secundario: ['Conheça Softwares e Aplicativos', '../../servicos/softwares-e-aplicativos/'],
  },
  datacar: {
    id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
    titulo: 'Defina o preço de cada veículo <span class="ac">com dados do mercado.</span>',
    texto: 'Agende uma demonstração e veja como o DataCar Navigator mostra o preço anunciado, o giro e a depreciação do modelo que você quer comprar ou vender.',
    primario: ['Solicitar demonstração', MAIL + 'Demonstra%C3%A7%C3%A3o%20do%20DataCar%20Navigator'], secundario: ['Conhecer o site do DataCar', 'https://www.datacarnavigator.com.br'],
  },
  genial: {
    id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
    titulo: 'Leve o controle de jornada <span class="ac">para o digital.</span>',
    texto: 'Conte como funciona o ponto na sua empresa e veja, com um especialista da Rumo, como seria um sistema sob medida para a sua jornada.',
    primario: ['Quero um sistema assim', MAIL + 'Sistema%20de%20controle%20de%20ponto%20como%20o%20Genial'], secundario: ['Conheça Softwares e Aplicativos', '../../servicos/softwares-e-aplicativos/'],
  },
  'telemedicina-veterinaria': {
    id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
    titulo: 'Leve o seu app <span class="ac">a um novo patamar.</span>',
    texto: 'Conte o desafio do seu aplicativo e veja, com um especialista da Rumo, como modernizar a base e levar o produto a novos mercados.',
    primario: ['Quero um app assim', MAIL + 'App%20de%20telemedicina%20veterin%C3%A1ria'], secundario: ['Conheça Softwares e Aplicativos', '../../servicos/softwares-e-aplicativos/'],
  },
  'agente-rh': {
    id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
    titulo: 'Leve um agente de IA <span class="ac">para o seu RH.</span>',
    texto: 'Conte como funciona o recrutamento na sua empresa e veja, com um especialista da Rumo, como seria um agente sob medida para o seu funil.',
    primario: ['Quero um agente assim', MAIL + 'Agente%20de%20RH'], secundario: ['Conheça Inteligência Artificial', '../../servicos/inteligencia-artificial/'],
  },
  outsourcing: {
    id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
    titulo: 'Reforce o seu time <span class="ac">sem parar a operação.</span>',
    texto: 'Conte quais perfis você precisa e receba, com um especialista da Rumo, a proposta de alocação para a sua operação.',
    primario: ['Montar meu time', MAIL + 'Outsourcing%20de%20TI'], secundario: ['Conheça a Terceirização', '../../servicos/terceirizacao/'],
  },
};
const alvo = u => /^https?:/.test(u) ? ' target="_blank" rel="noopener"' : '';

const card = c => `<!-- S14 · CTA final no padrão do site (E72): card da página de IA, com a ampulheta de pixels da Home por trás e a grade de pontos que segue o cursor -->
<section class="cs" id="${c.id}" aria-labelledby="${c.hid}">
  <canvas class="cs-areia" id="csAreia" aria-hidden="true"></canvas>
  <div class="wrap">
    <div class="cs-card rv" id="csCard">
      <canvas class="cs-dots" id="csDots" aria-hidden="true"></canvas>
      <span class="cs-lt" aria-hidden="true"></span><span class="cs-veil" aria-hidden="true"></span>
      <div class="cs-in">
        <span class="micro-l">${c.olho}</span>
        <h2 class="h2" id="${c.hid}">${c.titulo}</h2>
        <p class="lead">${c.texto}</p>
        <div class="cs-acts"><a class="btn btn-primary lg" href="${c.primario[1]}">${c.primario[0]} ${SETA}</a><a class="link" href="${c.secundario[1]}"${alvo(c.secundario[1])}>${c.secundario[0]} ${SETA}</a></div>
      </div>
    </div>
  </div>
</section>`;

const CSS = `<style data-padrao>
/* ---------- padrão do site (E72, v0.8.36) ---------- */
/* títulos: degradê cinza intercalado com o azul da marca, como no hero da Home */
:is(h1,h2):has(.ac,.azul,.tone){color:transparent;-webkit-text-fill-color:transparent;background:var(--heading-gradient);-webkit-background-clip:text;background-clip:text}
/* o trecho azul usa o acento: ciano em todas as páginas (accent = brand) e a cor do produto nas páginas de produto (data-produto, guia 2.5) */
:is(h1,h2) :is(.ac,.azul,.tone){color:var(--accent-text);-webkit-text-fill-color:var(--accent-text)}
:is(h1,h2):has([data-b]){background:none}
:is(h1,h2) [data-b]:not(.tone){background:var(--heading-gradient);-webkit-background-clip:text;background-clip:text}
/* última seção: card da página de IA, com o rótulo e os botões dele */
/* top headline: modelo da página de IA, bolinha azul + texto mono em caixa alta, sem pílula */
.micro-l{font-weight:400;display:inline-flex;align-items:center;gap:10px;font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--fg-muted)}
.micro-l::before{flex:none;content:"";width:6px;height:6px;border-radius:50%;background:var(--accent)}
.cs{position:relative;overflow:hidden;isolation:isolate;padding-block:var(--section-y)}
.cs-areia{position:absolute;inset:0;width:100%;height:100%;display:block;z-index:-1;pointer-events:none}
.cs-card{position:relative;min-height:480px;border-radius:var(--radius-panel);overflow:hidden;isolation:isolate;background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08),0 40px 90px -40px rgba(0,0,0,.95);display:flex;align-items:center;justify-content:center;text-align:center;padding:72px 48px}
.cs-dots{position:absolute;inset:0;width:100%;height:100%;z-index:-2}
.cs-lt{position:absolute;inset:0 0 auto 0;height:360px;z-index:-1;pointer-events:none;mix-blend-mode:screen;background:linear-gradient(90deg,transparent 18%,rgba(127,216,245,.35) 35%,rgba(242,251,255,.8) 50%,rgba(127,216,245,.35) 65%,transparent 82%) top/100% 1px no-repeat,radial-gradient(38% 80% at 50% 0%,rgba(191,239,255,.22),rgba(127,216,245,.16) 14%,rgba(0,172,229,.1) 38%,rgba(0,90,120,.04) 68%,transparent 100%)}
.cs-veil{position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(46% 44% at 50% 52%,rgba(0,0,0,.92),rgba(0,0,0,.6) 55%,rgba(0,0,0,0) 100%)}
.cs-in{display:flex;flex-direction:column;align-items:center;gap:24px;max-width:720px}
.cs-in .h2{margin:0}
.cs-in .lead{max-width:560px;margin:0}
.cs-acts{display:flex;gap:24px;align-items:center;flex-wrap:wrap;justify-content:center;margin-top:8px}
@media (max-width:640px){.cs-card{padding:48px 24px;min-height:0}}
</style>
`;

const JS = `<script data-padrao>
/* padrão do site (E72): card final, com a ampulheta de pixels da Home atrás e a grade de pontos com foco de luz que segue o cursor */
(function(){
const $ = s => document.querySelector(s);
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
const tok = getComputedStyle(document.documentElement);
const rgb = (n, t = tok) => { const h = t.getPropertyValue(n).trim().replace('#', ''); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)).join(','); };
// página de produto (data-produto): pixels e pontos na cor do produto, no lugar do ciano (guia 2.5)
const prod = document.querySelector('main[data-produto]'), ACC = prod ? rgb('--accent', getComputedStyle(prod)) : null;
(function areia(){
  const cv = $('#csAreia'); if (!cv) return;
  const box = cv.parentElement, ctx = cv.getContext('2d');
  const CI = ACC || rgb('--color-rumo-500'), CL = ACC || rgb('--color-light-near'), CE = ACC || rgb('--color-rumo-800'), CW = rgb('--color-light-core');
  const G = 6;
  let W = 0, H = 0, cx = 0, cy = 0, meia = 0, cintura = 0, campo = null, parts = [], rodando = false, last = 0;
  const altura = x => cintura + (meia - cintura) * Math.pow(Math.min(1, Math.abs(x - cx) / cx), 1.35);
  const snap = v => Math.round(v / G) * G;
  const nova = x => ({ x, v: (Math.random() * 2 - 1), s: 50 + Math.random() * 110, b: Math.random() < .08 });
  function montar(){
    const r = box.getBoundingClientRect(); W = r.width; H = r.height;
    const dpr = Math.min(1.5, devicePixelRatio || 1); cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    cx = W / 2; cy = H / 2; meia = Math.min(H * .34, 300); cintura = 60;
    campo = document.createElement('canvas'); campo.width = cv.width; campo.height = cv.height;
    const c = campo.getContext('2d'); c.setTransform(dpr, 0, 0, dpr, 0, 0);
    for (let x = 0; x <= W; x += G) { const h = altura(x); for (let y = snap(cy - h); y <= cy + h; y += G) { const borda = Math.abs(y - cy) / h, perto = 1 - Math.min(1, Math.abs(x - cx) / cx), a = (.05 + .22 * perto) * (1 - borda * .6) * (.4 + Math.random() * .6); c.fillStyle = 'rgba(' + (Math.random() < .5 ? CE : CI) + ',' + a.toFixed(3) + ')'; c.fillRect(x - 1.5, y - 1.5, 3, 3); } }
    parts = Array.from({ length: Math.round(W / 4) }, () => nova(Math.random() * W));
  }
  function quadro(dt){
    ctx.clearRect(0, 0, W, H); ctx.drawImage(campo, 0, 0, W, H);
    for (const p of parts) {
      p.x += p.s * dt * (1 + 1.4 * (1 - Math.min(1, Math.abs(p.x - cx) / cx)));
      if (p.x > W + 12) Object.assign(p, nova(-12));
      for (let k = 3; k >= 0; k--) { const x = p.x - k * G, h = altura(x), y = snap(cy + p.v * h), perto = 1 - Math.min(1, Math.abs(x - cx) / cx); const a = (1 - k / 4) * (.35 + .65 * perto); ctx.fillStyle = 'rgba(' + (k === 0 ? (p.b ? CW : CL) : CI) + ',' + a.toFixed(3) + ')'; ctx.fillRect(snap(x) - 1.5, y - 1.5, 3, 3); }
    }
    for (let k = 0; k < 24; k++) { const x = snap(cx + (Math.random() * 2 - 1) * cx * .5), h = altura(x), y = snap(cy + (Math.random() * 2 - 1) * h); ctx.fillStyle = 'rgba(' + CL + ',' + (.3 + Math.random() * .5).toFixed(2) + ')'; ctx.fillRect(x - 1.5, y - 1.5, 3, 3); }
  }
  function laco(ts){ if (!rodando) return; const dt = Math.min(.05, (ts - (last || ts)) / 1000); last = ts; quadro(dt); requestAnimationFrame(laco); }
  montar(); quadro(0);
  addEventListener('resize', () => { montar(); quadro(0); });
  if (reduce || !('IntersectionObserver' in window)) return;
  new IntersectionObserver(es => { const v = es[0].isIntersecting; if (v && !rodando) { rodando = true; last = 0; requestAnimationFrame(laco); } rodando = v; }).observe(box);
})();
(function pontos(){
  const cv = $('#csDots'), card = $('#csCard'); if (!cv || !card) return;
  const c = cv.getContext('2d');
  const CW = rgb('--color-light-core'), CL = ACC || rgb('--color-light-near');
  let W, H, sx, sy, tx, ty, rodando = false;
  function medir(){ const r = cv.getBoundingClientRect(); W = r.width; H = r.height; const dpr = Math.min(1.5, devicePixelRatio || 1); cv.width = W * dpr; cv.height = H * dpr; c.setTransform(dpr, 0, 0, dpr, 0, 0); sx = tx = W / 2; sy = ty = H * .42; }
  function desenhar(t){
    c.clearRect(0, 0, W, H);
    if (!fine && !reduce) { tx = W / 2 + Math.sin(t * .0004) * W * .18; ty = H * .42 + Math.cos(t * .0003) * H * .12; }
    sx += (tx - sx) * .12; sy += (ty - sy) * .12;
    const R = 320;
    for (let x = 12; x < W; x += 24) for (let y = 12; y < H; y += 24) {
      const d = Math.hypot(x - sx, y - sy), k = Math.max(0, 1 - d / R), e = k * k * (3 - 2 * k);
      c.fillStyle = 'rgba(' + (e > .02 ? CL : CW) + ',' + (.1 + e * .55).toFixed(3) + ')';
      c.beginPath(); c.arc(x, y, .8 + e * 1.1, 0, 6.283); c.fill();
    }
  }
  function laco(t){ if (rodando) desenhar(t); requestAnimationFrame(laco); }
  medir(); addEventListener('resize', medir);
  card.addEventListener('pointermove', e => { const r = cv.getBoundingClientRect(); tx = e.clientX - r.left; ty = e.clientY - r.top; });
  card.addEventListener('pointerleave', () => { tx = W / 2; ty = H * .42; });
  if (reduce || !('IntersectionObserver' in window)) { desenhar(0); return; }
  new IntersectionObserver(es => { rodando = es[0].isIntersecting; }).observe(card);
  requestAnimationFrame(laco);
})();
})();
</script>
`;

const cortar = (h, ini, fim) => { const a = h.indexOf(ini); if (a < 0) return h; const b = h.indexOf(fim, a); if (b < 0) throw new Error('fim não achado: ' + fim); return h.slice(0, a) + h.slice(b); };
// troca só dentro do <main>, sem tocar no menu (<header class="nav">) quando ele estiver lá dentro
function noMain(h, fn) {
  const a = h.indexOf('<main'), b = h.lastIndexOf('</main>'); if (a < 0 || b < 0) throw new Error('sem <main>');
  const m = h.slice(a, b).split(/(<header class="nav"[\s\S]*?<\/header>)/);
  return h.slice(0, a) + m.map((x, i) => i % 2 ? x : fn(x)).join('') + h.slice(b);
}

// cta: card final próprio (o blog passa um por artigo, conforme o tema, 2026-12-16)
export function aplicarPadrao(h, pagina, cta) {
  if (!['home', 'infra', 'ia', 'software', 'terceirizacao', 'pricefleet', 'sgae', 'datacar', 'genial', 'telemedicina-veterinaria', 'agente-rh', 'outsourcing', 'blog', 'contato', '404'].includes(pagina)) throw new Error('página desconhecida: ' + pagina);
  h = h.replace(/<style data-padrao>[\s\S]*?<\/style>\n?/, '').replace(/<script data-padrao>[\s\S]*?<\/script>\n?/, '');
  // fundo no preto da Home
  h = h.replace(/<html lang="pt-BR"(?![^>]*data-fundo)/, '<html lang="pt-BR" data-fundo="preto-puro"')
    .replace(/rgba\(5,5,5,/g, 'rgba(0,0,0,').replace(/rgb\(5 5 5 \//g, 'rgb(0 0 0 /');
  // última seção
  if (cta || CTA[pagina]) {
    const a = h.indexOf('<!-- S14'); if (a < 0) throw new Error('sem S14 em ' + pagina);
    const b = h.indexOf('</section>', a) + '</section>'.length;
    h = h.slice(0, a) + card(cta || CTA[pagina]) + h.slice(b);
  }
  if (pagina === 'ia') {
    const a = h.indexOf('<!-- S14'), b = h.indexOf('</section>', a) + '</section>'.length, f = h.indexOf('<!-- S13');
    if (a >= 0 && f > a) { const s14 = h.slice(a, b); h = h.slice(0, a) + h.slice(b).replace(/^\n+/, ''); const fim = h.lastIndexOf('</main>'); h = h.slice(0, fim) + s14 + '\n\n' + h.slice(fim); }
    h = cortar(h, '/* ---------- consultoria: ampulheta de pixels da Home (S19) atrás do card', '/* ---------- demonstração:');
  }
  // links para a página de Infraestrutura (publicada em 2026-12-13): no menu e no rodapé apontavam para a seção da Home
  if (pagina === 'home') h = h.replace(/href="(?:\/\.claude\/fontes-paginas\/home-v2\/)?#infraestrutura"/g, 'href="servicos/infraestrutura/"')
    .replace(/href="(?:\/\.claude\/fontes-paginas\/home-v2\/)?#servicos">Infraestrutura e Cibersegurança/g, 'href="servicos/infraestrutura/">Infraestrutura e Cibersegurança')
    .replace('id="infraestrutura" href="contato/"', 'id="infraestrutura" href="servicos/infraestrutura/"');
  if (['ia', 'software', 'terceirizacao'].includes(pagina)) h = h.replaceAll('href="../../#infraestrutura"', 'href="../infraestrutura/"')
    .replaceAll('href="../../#servicos">Infraestrutura e Cibersegurança', 'href="../infraestrutura/">Infraestrutura e Cibersegurança');
  // links para a página do PriceFleet (2026-12-13): no menu e no rodapé apontavam para a Home; o card da Home levava direto ao site do produto
  if (pagina === 'home') h = h.replace(/href="(?:\/\.claude\/fontes-paginas\/home-v2\/)?#(?:servicos|top)">PriceFleet</g, 'href="produtos/pricefleet/">PriceFleet<')
    .replace('href="https://pricefleet.com.br" target="_blank" rel="noopener">Conhecer o PriceFleet', 'href="produtos/pricefleet/">Conhecer o PriceFleet');
  if (['infra', 'ia', 'software', 'terceirizacao', 'pricefleet', 'sgae', 'datacar', 'genial', 'telemedicina-veterinaria', 'agente-rh', 'outsourcing'].includes(pagina)) h = h.replace(/href="\.\.\/\.\.\/(?:#servicos|#top)?">PriceFleet</g, 'href="../../produtos/pricefleet/">PriceFleet<');
  // links para a página do SGAE (2026-12-13): menu, rodapé e o botão do card da Home
  if (pagina === 'home') h = h.replace(/href="(?:\/\.claude\/fontes-paginas\/home-v2\/)?#(?:servicos|top)">SGAE</g, 'href="produtos/sgae/">SGAE<')
    .replace(/href="contato\/">Falar sobre o SGAE/, 'href="produtos/sgae/">Conhecer o SGAE');
  if (['infra', 'ia', 'software', 'terceirizacao', 'pricefleet', 'sgae', 'datacar', 'genial', 'telemedicina-veterinaria', 'agente-rh', 'outsourcing'].includes(pagina)) h = h.replace(/href="\.\.\/\.\.\/(?:#servicos|#top)?">SGAE</g, 'href="../../produtos/sgae/">SGAE<');
  // links para a página do DataCar (2026-12-13): menu, rodapé e o card da Home, que levava direto ao site do produto
  if (pagina === 'home') h = h.replace(/href="(?:\/\.claude\/fontes-paginas\/home-v2\/)?#(?:servicos|top)">DataCar</g, 'href="produtos/datacar/">DataCar<')
    .replace('href="https://www.datacarnavigator.com.br" target="_blank" rel="noopener">Conhecer o DataCar', 'href="produtos/datacar/">Conhecer o DataCar');
  if (['infra', 'ia', 'software', 'terceirizacao', 'pricefleet', 'sgae', 'datacar', 'genial', 'telemedicina-veterinaria', 'agente-rh', 'outsourcing'].includes(pagina)) h = h.replace(/href="\.\.\/\.\.\/(?:#servicos|#top)?">DataCar</g, 'href="../../produtos/datacar/">DataCar<');
  // links para a página do Genial (2026-12-14): menu e rodapé apontavam para a Home
  if (pagina === 'home') h = h.replace(/href="(?:\/\.claude\/fontes-paginas\/home-v2\/)?#(?:servicos|top)">Genial</g, 'href="produtos/genial/">Genial<');
  if (['infra', 'ia', 'software', 'terceirizacao', 'pricefleet', 'sgae', 'datacar', 'genial', 'telemedicina-veterinaria', 'agente-rh', 'outsourcing'].includes(pagina)) h = h.replace(/href="\.\.\/\.\.\/(?:#servicos|#top)?">Genial</g, 'href="../../produtos/genial/">Genial<');
  if (pagina === 'home') h = h.replace("const cv = $('#dots'), c = cv.getContext('2d'), sec = $('#cta');", "const cv = $('#dots'); if (!cv) return; const c = cv.getContext('2d'), sec = $('#cta');");
  h = noMain(h, m => m
    // top headline no modelo da IA: bolinha azul + caixa alta (no lugar do ícone 3 × 3, do eyebrow, do olho em degradê e da pílula)
    .replace(/<span class="hp-ml">\s*<svg[^>]*class="ml-i"[^>]*>[\s\S]*?<\/svg>\s*/g, '<span class="hp-ml micro-l">')
    .replace(/<span class="ml( [^"]*)?">(?:\s*<svg[^>]*class="ml-i"[^>]*>[\s\S]*?<\/svg>\s*)?/g, '<span class="micro-l$1">')
    .replace(/<span class="eyebrow( [^"]*)?"><span class="dot"><\/span>/g, '<span class="micro-l$1">')
    .replace(/<span class="olho">/g, '<span class="micro-l">')
    .replace(/<span class="pill" data-b="fill"><i aria-hidden="true"><\/i>/g, '<span class="micro-l" data-b="fill">')
    // títulos sem a parte azul
    .replace(/>Perguntas frequentes<\/h2>/g, '>Perguntas <span class="ac">frequentes</span></h2>')
    .replace(/>Como trabalhamos<\/h2>/g, '>Como <span class="ac">trabalhamos</span></h2>'));
  const c = h.indexOf('</head>'); h = h.slice(0, c) + CSS + h.slice(c);
  const j = h.lastIndexOf('</body>'); h = h.slice(0, j) + JS + h.slice(j);
  return h;
}

// uso direto: aplica às páginas que não têm gerador próprio em dia
if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const raiz = process.argv[2] || '.';
  for (const [pasta, pagina] of [['inteligencia-artificial', 'ia'], ['softwares-e-aplicativos', 'software'], ['terceirizacao', 'terceirizacao']]) {
    const f = join(raiz, 'servicos', pasta, 'index.html');
    const s = aplicarPadrao(readFileSync(f, 'utf8'), pagina);
    writeFileSync(f, s); console.log('ok', f, s.length);
  }
}
