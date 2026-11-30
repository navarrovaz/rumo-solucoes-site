// Teste (2026-11-30, pedido do usuário): o hero da Home com o título e o top headline no tratamento da página Softwares e Aplicativos.
// - título: Geist 500 (como o título do hero de Softwares), no lugar de 600;
// - top headline: Geist Mono 12px, peso 500, espaçamento do token label, cinza, sem a pílula;
//   com o ícone 3 × 3 (5 quadradinhos acesos em X) que gira 90° ao aparecer e mais 90° no hover.
// Gera uma CÓPIA fora do que vai para o ar: .claude/fontes-paginas/teste-home/index.html
// (a publicação copia só index.html, design-system, assets e servicos; o verificador não varre .claude).
// A Home publicada não muda. Título 500 e rótulo sem caixa alta fogem do guia (display 600; label em caixa alta, 3.3):
// se aprovado, é saída A ou B.
//   node .claude/fontes-paginas/teste-home/teste-topo.mjs <raiz>
import { readFileSync, writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const raiz = process.argv[2];
const aqui = dirname(fileURLToPath(import.meta.url));
const AQUI_URL = '/.claude/fontes-paginas/teste-home/';
let h = readFileSync(join(raiz, 'index.html'), 'utf8');
const troca = (a, b) => { if (!h.includes(a)) throw new Error('não achei: ' + a.slice(0, 80)); h = h.replace(a, b); };

// caminhos: a cópia mora em outra pasta; os relativos passam a partir da raiz e as âncoras ficam nesta página
troca('<head>', '<head>\n<base href="/">');
h = h.replaceAll('href="#', 'href="' + AQUI_URL + '#');

const ICONE = '<svg class="ml-i" viewBox="0 0 13 13" aria-hidden="true"><path class="a" d="M0 0h3v3H0zM10 0h3v3h-3zM5 5h3v3H5zM0 10h3v3H0zM10 10h3v3h-3z"/><path class="b" d="M5 0h3v3H5zM0 5h3v3H0zM10 5h3v3h-3zM5 10h3v3H5z"/></svg>';
const PILULA = /<a class="pill solo rv-h" href="([^"]*)">Outsourcing e sustentação de TI <svg[^>]*>.*?<\/svg><\/a>/s;
// desde 2026-11-30 a Home local já traz a pílula no padrão da Terceirização com o ícone; nesse caso o teste só muda o título
if (PILULA.test(h)) h = h.replace(PILULA, (m, href) => `<a class="ml rv-h" href="${href}">${ICONE}Outsourcing e sustentação de TI</a>`);

troca('</style></head>', `
/* ---------- TESTE (não publicado): título e top headline da Home no tratamento de Softwares e Aplicativos ---------- */
.hero h1.display{font-weight:500}
.hero .ml{display:inline-flex;align-items:center;gap:10px;font-family:var(--font-mono);font-weight:500;font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);color:var(--fg-muted);text-decoration:none}
.hero .ml:hover{color:var(--fg)}
.ml-i{width:13px;height:13px;flex:none;transition:transform var(--dur-slow) var(--ease-out)}
.ml-i .a{fill:var(--brand)}.ml-i .b{fill:var(--brand);opacity:.3}
.ml.gira .ml-i{transform:rotate(90deg)}
.ml:hover .ml-i{transform:rotate(180deg)}
@media (prefers-reduced-motion:reduce){.ml-i{transition:none}}
.teste-topo{position:fixed;left:16px;bottom:16px;z-index:999;padding:8px 14px;border-radius:999px;background:#0b0a08;box-shadow:inset 0 0 0 1px rgba(255,255,255,.2);font-family:"Geist Mono",monospace;font-size:12px;color:#e7e9ea}
</style></head>`);
troca('<main id="top">', '<p class="teste-topo">Teste: título e top headline de Softwares</p>\n<main id="top">');
troca('</body>', '<script>setTimeout(() => { const m = document.querySelector(".hero .ml"); if (m) m.classList.add("gira"); }, 700);</script>\n</body>');

const destino = join(aqui, 'index.html');
writeFileSync(destino, h);
console.log('ok', destino);
