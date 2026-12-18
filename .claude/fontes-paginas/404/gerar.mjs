// Página de erro 404 (2026-12-18): gera 404.html na raiz do site.
//   node .claude/fontes-paginas/404/gerar.mjs <raiz do repositório>
//
// Substitui a 404 do site anterior (Astro), que ainda tinha o visual antigo. Vale para qualquer endereço que não existe:
// no servidor do Azure o nginx entrega /404.html com o código 404; no GitHub Pages o próprio Pages usa o 404.html da raiz.
// Como a página aparece em qualquer profundidade de endereço, os links são relativos à raiz do site e um <base> no topo do
// <head> aponta para ela: "/" em rumosolucoes.com e "/rumo-solucoes-site/" no GitHub Pages.
//
// Menu, rodapé e scripts comuns vêm da página Softwares e Aplicativos, como no Contato e no blog.
import { readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { aplicarPadrao } from '../padrao/padrao.mjs';

const raiz = process.argv[2] || '.';
const ORIGEM = '/servicos/softwares-e-aplicativos/';

const sw = readFileSync(join(raiz, 'servicos', 'softwares-e-aplicativos', 'index.html'), 'utf8').replace(/\r\n/g, '\n')
  .replace(/<style data-padrao>[\s\S]*?<\/style>\n?/, '').replace(/<script data-padrao>[\s\S]*?<\/script>\n?/, '');
const trecho = (ini, fim, comFim = false) => {
  const a = sw.indexOf(ini), b = sw.indexOf(fim, a + ini.length);
  if (a < 0 || b < 0) throw new Error('trecho não encontrado: ' + ini);
  return sw.slice(a, comFim ? b + fim.length : b);
};
// links da página de origem reescritos para a raiz do site (resolvidos pelo <base>); âncoras da própria página
// apontariam para a Home por causa do <base>, então "#top" vira o início desta página pelo script do menu
const links = h => h.replace(/ aria-current="page"/g, '').replace(/(href|src)="([^"]*)"/g, (m, at, v) => {
  if (!v || /^(?:[a-z]+:|\/\/)/i.test(v)) return m;
  if (v.startsWith('#')) return `${at}="./${v}"`;
  const u = new URL(v, 'https://x' + ORIGEM);
  return `${at}="${u.pathname.slice(1) || './'}${u.search}${u.hash}"`;
});
const B = {
  css: trecho(':root{color-scheme:dark}', '/* ---------- S02 · hero') + '\n' + trecho('/* ---------- rodapé', '/* ---------- responsivo'),
  corpo: trecho('</style></head><body>', '<header class="nav"').replace('</style></head><body>', ''),
  menu: links(trecho('<header class="nav"', '<main id="top">').trimEnd()),
  rodape: links(trecho('<footer>', '</footer>', true)),
  js: trecho('<script src="https://cdn.jsdelivr.net/npm/lenis', '/* ---------- hero: a luz de cima'),
};

const seta = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>';
const atalhos = [
  ['servicos/terceirizacao/', 'Terceirização de TI'],
  ['servicos/softwares-e-aplicativos/', 'Softwares e Aplicativos'],
  ['servicos/inteligencia-artificial/', 'Inteligência Artificial'],
  ['servicos/infraestrutura/', 'Infraestrutura'],
  ['blog/', 'Blog'],
];

const main = `<main id="top">

<!-- S02 · Página não encontrada -->
<section class="nf" aria-labelledby="nfT">
  <div class="wrap">
    <span class="micro-l rv">Erro 404</span>
    <h1 class="nf-t rv" id="nfT">Página não <span class="ac">encontrada</span></h1>
    <p class="nf-l rv">O endereço que você abriu não existe ou mudou de lugar. Volte ao início ou fale com a Rumo.</p>
    <div class="nf-b rv">
      <a class="btn btn-primary lg" href="./">Ir para o início ${seta}</a>
      <a class="btn btn-secondary lg" href="contato/">Falar com a Rumo</a>
    </div>
    <nav class="nf-at rv" aria-label="Páginas mais procuradas">
      <span class="nf-at-r">Páginas mais procuradas</span>
      <ul>${atalhos.map(([h, t]) => `<li><a href="${h}">${t}</a></li>`).join('')}</ul>
    </nav>
  </div>
</section>

</main>`;

const CSS = `
/* ---------- 404 */
.nf{padding:calc(72px + clamp(64px,9vw,140px)) 0 clamp(96px,10vw,160px)}
.nf-t{margin:20px 0 0;font-size:var(--text-display);line-height:var(--text-display--line-height);letter-spacing:var(--text-display--letter-spacing);font-weight:var(--text-display--font-weight);max-width:14ch}
.nf-l{margin:24px 0 0;max-width:520px;font-size:var(--text-lead,1.25rem);line-height:1.5;color:var(--fg-muted);text-wrap:pretty}
.nf-b{display:flex;flex-wrap:wrap;gap:12px;margin-top:40px}
.nf-at{margin-top:clamp(64px,7vw,104px);padding-top:28px;border-top:1px solid var(--border)}
.nf-at-r{display:block;font-family:var(--font-mono);font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--fg-subtle)}
.nf-at ul{display:flex;flex-wrap:wrap;gap:10px 28px;margin:16px 0 0;padding:0;list-style:none}
.nf-at a{color:var(--fg-muted);text-decoration:none;transition:color var(--dur-fast) var(--ease-out)}
.nf-at a:hover,.nf-at a:focus-visible{color:var(--fg)}
footer{background:var(--color-ink-950)}
`;

const head = `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<script>document.write('<base href="' + (location.hostname.endsWith('github.io') ? '/rumo-solucoes-site/' : '/') + '">')</script>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Página não encontrada | Rumo Soluções</title>
<meta name="robots" content="noindex">
<meta name="description" content="A página que você procurou não foi encontrada no site da Rumo Soluções.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="design-system/tokens.css">
<style>
/* Página 404 sobre a base da página Softwares e Aplicativos. Valores em design-system/tokens.css */
`;

const saida = head + B.css + CSS + '</style></head><body>' + B.corpo + B.menu + '\n\n' + main + '\n\n' + B.rodape + '\n\n' + B.js + '\n})();\n</script>\n</body></html>\n';
const arq = join(raiz, '404.html');
writeFileSync(arq, aplicarPadrao(saida, '404'));
console.log('ok', arq);
