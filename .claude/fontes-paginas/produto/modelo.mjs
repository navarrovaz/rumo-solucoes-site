// Modelo padrão das páginas de produto (guia 12.4, E73, aprovado em 2026-12-13 a partir da página do PriceFleet).
// Cada produto tem um gerar.mjs com o conteúdo (P) e chama gerarProduto(raiz, P), que escreve produtos/<slug>/index.html.
// Blocagem: hero (preto) → sobre (branco) → serviços prestados (cinza) → desafio (preto) → solução (branco, cinza, branco)
// → resultados (preto) → FAQ (branco) → card final do padrão (preto). No preto, o padrão do site; nas faixas claras,
// tom neutro (data-tom="neutro", tokens.css seção 4) com títulos 100% pretos.
// Base visual: a página Softwares e Aplicativos (CSS comum, menu, rodapé, scripts comuns, FAQ) + padrao.mjs.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { aplicarPadrao } from '../padrao/padrao.mjs';
import { join, dirname } from 'node:path';

// ícones (traço 1,5, padrão .ico)
const I = d => `<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
export const SETA = I('<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>');
export const FORA = I('<path d="M7 17 17 7"/><path d="M8 7h9v9"/>');
export const ICO = {
  analise: I('<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/><path d="M8 13v-2"/><path d="M11 13V9"/><path d="M14 13v-3"/>'),
  arquitetura: I('<path d="m12 2 9 5-9 5-9-5z"/><path d="m3 12 9 5 9-5"/><path d="m3 17 9 5 9-5"/>'),
  integracoes: I('<path d="M9 2v6"/><path d="M15 2v6"/><path d="M6 8h12v4a6 6 0 0 1-12 0z"/><path d="M12 18v4"/>'),
  mais: I('<path d="M12 5v14"/><path d="M5 12h14"/>'),
};
export const MAIL = 'mailto:comercial@rumosolucoes.com?subject=';
const ml = t => `<span class="micro-l rv">${t}</span>`;
const nn = i => String(i + 1).padStart(2, '0');
const alvo = u => /^https?:/.test(u) ? ' target="_blank" rel="noopener"' : '';

export function gerarProduto(raiz, P) {
  const sw = readFileSync(join(raiz, 'servicos', 'softwares-e-aplicativos', 'index.html'), 'utf8').replace(/\r\n/g, '\n')
    .replace(/<style data-padrao>[\s\S]*?<\/style>\n?/, '').replace(/<script data-padrao>[\s\S]*?<\/script>\n?/, ''); // o padrão do site (E72) entra de novo no fim
  const trecho = (ini, fim, comFim = false) => {
    const a = sw.indexOf(ini), b = sw.indexOf(fim, a + ini.length);
    if (a < 0 || b < 0) throw new Error('trecho não encontrado: ' + ini);
    return sw.slice(a, comFim ? b + fim.length : b);
  };
  const cssComum = trecho(':root{color-scheme:dark}', '/* ---------- S02 · hero');
  const cssFaq = trecho('/* ---------- S13 · perguntas frequentes em pílulas', '/* ---------- S11 · CTA final com o formulário');
  const cssRodape = trecho('/* ---------- rodapé', '/* ---------- responsivo');
  const cssSluice = trecho('/* ---------- Softwares e Aplicativos (2026-11-29)', '/* 01 · hero */').replace(/^\/\* -+ Softwares[^\n]*\n/, '');
  const corpo = trecho('</style></head><body>', '<header class="nav"').replace('</style></head><body>', '');
  // menu e rodapé: a página fica em produtos/<slug>/, na mesma profundidade dos serviços; Softwares deixa de ser a página atual
  const links = h => h
    .replaceAll('href="./" aria-current="page"', 'href="../../servicos/softwares-e-aplicativos/"')
    .replaceAll('href="../infraestrutura/"', 'href="../../servicos/infraestrutura/"')
    .replaceAll(`href="../../produtos/${P.slug}/"`, 'href="./" aria-current="page"');
  const menu = links(trecho('<header class="nav"', '<main id="top">').trimEnd());
  const rodape = links(trecho('<footer>', '</footer>', true));
  const jsComum = trecho('<script src="https://cdn.jsdelivr.net/npm/lenis', '/* ---------- hero: a luz de cima');
  const jsCores = trecho('/* ---------- Softwares: cores dos tokens', '/* ---------- Softwares: faixa de pixels em gravata');
  const jsFaq = trecho('/* ---------- perguntas frequentes ---------- */', '\n})();\n</script>');
  const A = f => `../../assets/produtos/${P.slug}/${f}`;
  const img = (o, extra = 'loading="lazy" decoding="async"') => `<img src="${o.src || A(o.f)}" width="${o.w}" height="${o.h}" alt="${o.alt}" ${extra}>`;

  const main = `<main id="top">

<!-- S02 · Hero do produto (modelo 12.4): foto com traçado preto à esquerda (colunas 1 a 6), texto à direita (colunas 8 a 12) -->
<section class="pf-h" id="hero" aria-labelledby="hT">
  <div class="wrap pf-hg">
    <figure class="pf-hf rv">${img(P.hero, 'fetchpriority="high" decoding="async"')}</figure>
    <div class="pf-ht">
      ${ml(P.rotulo || 'Produto Rumo · ' + P.nome)}
      <h1 class="pf-t rv" id="hT">${P.titulo}</h1>
      <p class="pf-l rv">${P.lead}</p>
      <div class="pf-acts rv"><a class="btn btn-primary btn-luz lg" href="${P.primario[1]}"${alvo(P.primario[1])}>${P.primario[0]} ${SETA}</a><a class="btn btn-secondary lg" href="${P.secundario[1]}"${alvo(P.secundario[1])}>${P.secundario[0]}${alvo(P.secundario[1]) ? ' ' + FORA : ''}</a></div>
    </div>
  </div>
</section>

<!-- S03 · Sobre o projeto: título centrado e o texto em duas colunas -->
<section class="sec pf-so pf-claro" data-surface="light" id="sobre-o-projeto" aria-labelledby="soT">
  <div class="wrap">
    <div class="pf-cc">${ml('Sobre o projeto')}<h2 class="h2 rv" id="soT">${P.sobre.titulo}</h2></div>
    <div class="pf-so-g">${P.sobre.textos.map(t => `
      <p class="rv">${t}</p>`).join('')}
    </div>
  </div>
</section>

<!-- S04 · Serviços prestados: cabeçalho com título à esquerda e texto à direita; três cards brancos com ícone -->
<section class="sec pf-cinza" data-surface="light" id="servicos-prestados" aria-labelledby="spT">
  <div class="wrap">
    <div class="sh"><div class="sh-t">${ml('Serviços prestados')}<h2 class="h2 rv" id="spT">${P.servicos.titulo}</h2></div><p class="sh-p rv">${P.servicos.texto}</p></div>
    <ul class="pf-sv">${P.servicos.itens.map(([k, t, p]) => `<li class="pf-sc rv"><span class="pf-ic">${ICO[k]}</span><h3>${t}</h3><p>${p}</p></li>`).join('')}</ul>
  </div>
</section>

<!-- S05 · O desafio: linhas com foto em preto e branco à esquerda e o número, o título e o texto à direita -->
<section class="sec" id="desafio" aria-labelledby="dsT">
  <div class="wrap">
    <div class="sh"><div class="sh-t">${ml('O desafio')}<h2 class="h2 rv" id="dsT">${P.desafio.titulo}</h2></div><p class="sh-p rv">${P.desafio.texto}</p></div>
    <ol class="pf-ds">${P.desafio.itens.map((d, i) => `<li class="pf-dl rv"><figure class="pf-df">${img(d)}</figure><div class="pf-dt"><span class="pf-n">${nn(i)}</span><h3>${d.t}</h3><p>${d.p}</p></div></li>`).join('')}</ol>
  </div>
</section>

<!-- S06 · A solução: telas reais do sistema, cada uma na sua faixa (branco, cinza, branco),
     com o texto num card branco que avança sobre a tela, alternando os lados -->
${P.solucao.itens.map((s, i) => `${i ? `<!-- S06 · A solução, tela ${i + 1} (${i % 2 ? 'cinza' : 'branco'}) -->\n` : ''}<section class="sec pf-sf ${i % 2 ? 'pf-cinza' : 'pf-claro'}" data-surface="light"${i ? ` aria-label="${s.t}"` : ' id="solucao" aria-labelledby="slT"'}>
  <div class="wrap">
    ${i ? '' : `<div class="sh"><div class="sh-t">${ml('A solução')}<h2 class="h2 rv" id="slT">${P.solucao.titulo}</h2></div><p class="sh-p rv">${P.solucao.texto}</p></div>`}
    <article class="pf-sb${i % 2 ? ' pf-sb--e' : ''}"><div class="pf-jan${s.solta ? ' pf-jan--solta' : ''} rv">${s.solta ? '' : '<span class="pf-bar" aria-hidden="true"><i></i><i></i><i></i></span>'}${img(s)}</div><div class="pf-cd rv"><span class="pf-n">${nn(i)}</span><h3>${s.t}</h3><p>${s.p}</p></div></article>
  </div>
</section>`).join('\n\n')}

<!-- S07 · Os resultados: título, texto e foto à esquerda; números grandes com contagem à direita -->
<section class="sec pf-rs" id="resultados" aria-labelledby="rsT">
  <div class="wrap pf-rg">
    <div class="pf-re">
      ${ml('Os resultados')}
      <h2 class="h2 rv" id="rsT">${P.resultados.titulo}</h2>
      <p class="rv">${P.resultados.texto}</p>
      <figure class="pf-rf rv">${img(P.resultados.img)}</figure>
    </div>
    <ul class="pf-nums">${P.resultados.itens.map(([n, s, t]) => `<li class="rv"><b class="pf-num" data-n="${n}" data-s="${s}">${n}${s}</b><span>${t}</span></li>`).join('')}</ul>
  </div>
</section>

<!-- S13 · Perguntas frequentes (padrão do site), sem repetir o que as seções já dizem -->
<section class="sec pf-claro" data-surface="light" id="faq" aria-labelledby="fqT">
  <div class="wrap">
    <div class="cab-e rv"><h2 class="h2" id="fqT">Perguntas <span class="ac">frequentes</span></h2><p>Não achou a sua? Escreva para o time e um especialista responde.</p><a class="link" href="mailto:comercial@rumosolucoes.com">comercial@rumosolucoes.com ${SETA}</a></div>
    <div class="faq rv">${P.perguntas.map(([q, a], i) => `<div class="qa"><h3><button class="qa-q" type="button" aria-expanded="false" aria-controls="fa${i}">${q}<span class="pm" aria-hidden="true">${ICO.mais}</span></button></h3><div class="qa-a" id="fa${i}" role="region"><div><p>${a}</p></div></div></div>`).join('')}</div>
  </div>
</section>

<!-- S14 · CTA final: trocado pelo card do padrão do site (padrao.mjs) -->
<section class="cs" id="contato"></section>

</main>`;

  const head = `<!doctype html><html lang="pt-BR" data-tom="neutro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>${P.nome} · Rumo Soluções</title>
<meta name="description" content="${P.descricao}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="../../design-system/tokens.css">
<style>
/* ${P.nome}: modelo das páginas de produto (12.4, E73) sobre a base da página Softwares e Aplicativos. Valores em design-system/tokens.css · design system v0.8.66 */
`;
  const saida = head + cssComum + '\n' + cssFaq + cssRodape + cssSluice + CSS + '</style></head><body>' + corpo
    + menu + '\n\n' + main + '\n\n' + rodape + '\n\n' + jsComum + jsCores + jsFaq + JS + '\n})();\n</script>\n</body></html>\n';
  const destino = join(raiz, 'produtos', P.slug, 'index.html');
  mkdirSync(dirname(destino), { recursive: true });
  writeFileSync(destino, aplicarPadrao(saida, P.slug)); // padrão do site (E72)
  console.log('ok', destino, saida.length, 'bytes');
}

// ---------------------------------------------------------------- CSS do modelo (só tokens)
const CSS = `
/* ---------- base: padrão do site no preto; faixas claras no tom neutro (branco ink-0 e cinza ink-50, títulos pretos, E73) ---------- */
/* botão com a luz que gira na borda: o mesmo da hero de Softwares e de Infraestrutura */
.btn-luz{overflow:hidden;isolation:isolate;background:transparent}
.btn-luz::before{content:"";position:absolute;left:50%;top:50%;width:300%;aspect-ratio:1;z-index:-2;transform:translate(-50%,-50%) rotate(0deg);background:conic-gradient(from 0deg,rgba(0,172,229,0) 0deg,rgba(0,172,229,0) 250deg,var(--color-light-near) 310deg,var(--color-light-core) 340deg,rgba(0,172,229,0) 360deg);animation:volta var(--dur-cinematic) var(--ease-in-out) var(--dur-slow) 1 both}
.btn-luz::after{content:"";position:absolute;inset:2px;z-index:-1;border-radius:inherit;background:var(--brand)}
.btn-luz:hover::before{animation:volta var(--dur-cinematic) linear infinite}
@keyframes volta{to{transform:translate(-50%,-50%) rotate(360deg)}}
body{margin:0}
h1,h2,.h2{font-weight:500;letter-spacing:-0.04em}
h3{font-weight:500}
.pf-claro,.pf-cinza{color:var(--fg)}
.pf-claro{background:var(--bg)}
.pf-cinza{background:var(--bg-sunken)}
.pf-sf+.pf-sf{padding-top:0}
.pf-sf.pf-cinza{padding-top:var(--section-y)}
.pf-sf.pf-cinza+.pf-sf{padding-top:var(--section-y)}
.pf-n{font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);color:var(--brand-text)}
.pf-claro .link,.pf-cinza .link{color:var(--fg)}

/* ---------- 01 · hero: foto à esquerda, texto à direita ---------- */
.pf-h{position:relative;padding:calc(72px + 64px) 0 var(--section-y-tight)}
.pf-hg{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:center}
.pf-hf{position:relative;grid-column:1 / 7;margin:0;aspect-ratio:6 / 5;border-radius:var(--radius-panel);overflow:hidden;background:var(--bg-sunken);box-shadow:0 0 0 1px var(--border-strong)}
/* traçado preto por cima da borda da foto */
.pf-hf::after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 4px var(--color-ink-1000);pointer-events:none}
.pf-hf img{display:block;width:100%;height:100%;object-fit:cover;object-position:45% center}
.pf-ht{grid-column:8 / 13;display:flex;flex-direction:column;align-items:flex-start}
.pf-t{margin:22px 0 0;font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing);text-wrap:balance}
.pf-l{margin:20px 0 0;max-width:32em;font-size:var(--text-lead);line-height:var(--text-lead--line-height);letter-spacing:var(--text-lead--letter-spacing);color:var(--fg-muted)}
.pf-acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:36px}

/* ---------- 02 · sobre o projeto: título centrado, texto em duas colunas ---------- */
.pf-cc{display:flex;flex-direction:column;align-items:center;gap:20px;text-align:center}
.pf-cc .h2{margin:0;max-width:960px}
.pf-so-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);margin-top:56px}
.pf-so-g p{margin:0;color:var(--fg-muted)}
.pf-so-g p:first-child{grid-column:2 / 7}
.pf-so-g p:last-child{grid-column:7 / 12}

/* ---------- 03 · serviços prestados: três cards ---------- */
.pf-sv{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--gutter);margin:0;padding:0;list-style:none}
.pf-sc{display:flex;flex-direction:column;align-items:flex-start;gap:16px;padding:32px;border-radius:var(--radius-lg);background:var(--surface);box-shadow:inset 0 0 0 1px var(--border)}
.pf-ic{display:grid;place-items:center;width:44px;height:44px;margin-bottom:24px;border-radius:var(--radius-md);background:var(--surface-tint);color:var(--fg)}
.pf-ic .ico{width:22px;height:22px}
.pf-sc h3{margin:0;font-size:var(--text-h4);line-height:var(--text-h4--line-height)}
.pf-sc p{margin:0;font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--fg-muted)}

/* ---------- 04 · o desafio: foto P&B e texto, com divisórias ---------- */
.pf-ds{margin:0;padding:0;list-style:none;border-bottom:1px solid var(--border)}
.pf-dl{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:center;padding:32px 0;border-top:1px solid var(--border)}
.pf-df{grid-column:1 / 7;margin:0;aspect-ratio:758 / 280;border-radius:var(--radius-lg);overflow:hidden;background:var(--bg-sunken)}
.pf-df img{display:block;width:100%;height:100%;object-fit:cover}
.pf-dt{grid-column:8 / 13;display:flex;flex-direction:column;align-items:flex-start;gap:12px}
.pf-dt h3{margin:0;font-size:var(--text-h3);line-height:var(--text-h3--line-height);letter-spacing:var(--text-h3--letter-spacing)}
.pf-dt p{margin:0;color:var(--fg-muted)}

/* ---------- 05 · a solução: tela em moldura de navegador e card de texto que avança sobre ela ---------- */
.pf-sb{position:relative;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:end}
.pf-jan{grid-column:1 / 10;grid-row:1;border-radius:var(--radius-lg);overflow:hidden;background:var(--surface);box-shadow:0 0 0 1px var(--border),0 32px 64px -32px rgba(0,0,0,.28)}
.pf-bar{display:flex;gap:6px;padding:12px 16px;border-bottom:1px solid var(--border);background:var(--surface-tint)}
.pf-bar i{width:9px;height:9px;border-radius:50%;background:var(--border-strong)}
.pf-jan img{display:block;width:100%;height:auto}
/* mockup que já traz o aparelho: sem a barra do navegador */
.pf-jan--solta{background:var(--bg-sunken)}
.pf-cd{grid-column:8 / 13;grid-row:1;z-index:1;display:flex;flex-direction:column;align-items:flex-start;gap:12px;margin-bottom:-48px;padding:32px;border-radius:var(--radius-lg);background:var(--surface);box-shadow:0 0 0 1px var(--border),0 24px 48px -20px rgba(0,0,0,.3)}
.pf-sb--e .pf-jan{grid-column:4 / 13}
.pf-sb--e .pf-cd{grid-column:1 / 6}
.pf-cd h3{margin:0;font-size:var(--text-h3);line-height:var(--text-h3--line-height);letter-spacing:var(--text-h3--letter-spacing)}
.pf-cd p{margin:0;font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--fg-muted)}

/* ---------- 06 · os resultados: números grandes com contagem ---------- */
.pf-rg{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:start}
.pf-re{grid-column:1 / 6;display:flex;flex-direction:column;align-items:flex-start;gap:20px}
.pf-re .h2{margin:0}
.pf-re p{margin:0;color:var(--fg-muted)}
.pf-rf{margin:16px 0 0;width:min(100%,320px);aspect-ratio:358 / 448;border-radius:var(--radius-lg);overflow:hidden;background:var(--bg-sunken)}
.pf-rf img{display:block;width:100%;height:100%;object-fit:cover}
.pf-nums{grid-column:7 / 13;margin:0;padding:0;list-style:none;border-bottom:1px solid var(--border)}
.pf-nums li{display:flex;flex-direction:column;gap:12px;padding:36px 0;border-top:1px solid var(--border)}
.pf-num{font-size:var(--text-display);line-height:var(--text-display--line-height);letter-spacing:var(--text-display--letter-spacing);font-weight:500;font-variant-numeric:tabular-nums;color:transparent;background:var(--heading-gradient);-webkit-background-clip:text;background-clip:text}
.pf-nums span{font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--fg-muted)}

/* ---------- responsivo ---------- */
@media (max-width:1100px){
  .nav-links{display:none}
  .foot{grid-template-columns:1fr 1fr 1fr}
  .foot .brand{grid-column:1/-1}
  .pf-sv{grid-template-columns:1fr}
}
@media (max-width:960px){
  .sh-t,.sh-p{grid-column:1 / -1}
  .sh-p{margin-top:20px}
  .pf-hf,.pf-ht{grid-column:1 / -1}
  .pf-hf{margin-bottom:48px;aspect-ratio:4 / 3}
  .pf-so-g p:first-child,.pf-so-g p:last-child{grid-column:1 / -1}
  .pf-so-g{row-gap:20px;margin-top:40px}
  .pf-df,.pf-dt{grid-column:1 / -1}
  .pf-df{margin-bottom:24px}
  .pf-jan,.pf-sb--e .pf-jan,.pf-cd,.pf-sb--e .pf-cd{grid-column:1 / -1}
  .pf-cd{grid-row:2;margin:-32px 16px 0}
  .pf-re,.pf-nums{grid-column:1 / -1}
  .pf-nums{margin-top:48px}
}
@media (max-width:640px){
  .nav-right .ai,.nav-right .btn{display:none}
  .menu-btn{display:inline-flex}
  .nav .wrap{gap:16px}
  .pf-h{padding-top:calc(72px + 24px)}
  .pf-l{font-size:var(--text-body);line-height:var(--text-body--line-height)}
  .pf-sc,.pf-cd{padding:24px}
  .pf-cd{margin:-24px 8px 0}
  .cab-e{grid-template-columns:1fr}
  .cab-e .link{grid-column:1;grid-row:auto;white-space:normal}
  .foot{grid-template-columns:1fr 1fr}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important}
  .js .rv{opacity:1;transform:none}
}
`;

// contagem dos resultados quando entram na tela (com movimento reduzido, o número já aparece pronto)
const JS = `
/* ---------- página de produto: contagem dos resultados ---------- */
(function(){
  const nums = $$('.pf-num'); if (!nums.length || reduce || !('IntersectionObserver' in window)) return;
  nums.forEach(el => { el.textContent = '0' + el.dataset.s; });
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; io.unobserve(e.target);
    const el = e.target, alvo = +el.dataset.n, t0 = performance.now(), dur = 1400;
    const passo = t => { const k = Math.min(1, (t - t0) / dur), v = 1 - Math.pow(1 - k, 3); el.textContent = Math.round(alvo * v) + el.dataset.s; if (k < 1) requestAnimationFrame(passo); };
    requestAnimationFrame(passo);
  }), { threshold: .4 });
  nums.forEach(el => io.observe(el));
})();
`;
