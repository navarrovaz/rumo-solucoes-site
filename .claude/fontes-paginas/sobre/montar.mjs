// Sobre a Rumo (2026-12-15, sétima rodada): gera sobre/index.html sobre a base da página do PriceFleet (CSS comum, menu, rodapé,
// scripts comuns e o padrão do site E72, com o card final). Preto do site com faixas claras no tom neutro; só a capa em WebGL vem das rodadas anteriores (E84 a E87).
// Conteúdo em main.html, estilos em estilo.css e resp.css, scripts em scripts.js (nesta pasta).
// Fatos: rumo-cowork/knowledge/rumo.md 1, 2, 4 (4.4 a 4.7), 6, 11 e 13.
//   node .claude/fontes-paginas/sobre/montar.mjs <raiz do repositório>
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const raiz = process.argv[2] || '.';
const aqui = dirname(fileURLToPath(import.meta.url));
const ler = f => readFileSync(join(aqui, f), 'utf8').replace(/\r\n/g, '\n');
const pf = readFileSync(join(raiz, 'produtos', 'pricefleet', 'index.html'), 'utf8').split(/\r?\n/);
const acha = (t, de = 0) => { const i = pf.findIndex((l, k) => k >= de && l.includes(t)); if (i < 0) throw new Error('marcador não achado: ' + t); return i; };
const fatia = (a, b) => pf.slice(a, b).join('\n');
const troca = (s, pares) => pares.reduce((t, [de, para]) => { if (!t.includes(de)) throw new Error('não achei: ' + de); return t.split(de).join(para); }, s);
const nivel = s => s.split('../../').join('../'); // a página fica em sobre/, um nível abaixo da raiz

const iBase = acha('/* ---------- base: padrão do site');
let head = troca(fatia(0, iBase), [
  ['<title>PriceFleet · Rumo Soluções</title>', '<title>Sobre a Rumo · Rumo Soluções</title>'],
  [pf[1], '<meta name="description" content="A Rumo Soluções desde 1997: nossa história, a cultura de RH e liderança presentes, o Rumo em Movimento, 4 anos seguidos no GPTW e qualidade certificada ISO 9001.">'],
  [pf[7], '/* Sobre a Rumo: base, navegação e rodapé da página do PriceFleet; página clara na referência Codify com as ações internas no painel azul da capa, selos do GPTW e da ISO e CTA próprio, e capa centralizada com o degradê vivo em WebGL (E84 a E101). Valores em design-system/tokens.css · design system v0.8.63 */'],
]);
const iBody = acha('body{margin:0}', iBase);
const base = fatia(iBase + 1, iBody) + '\n' + fatia(iBody, acha('.pf-claro .link', iBody) + 1); // botão com a luz na borda (btn-luz) e as faixas claras neutras (.pf-claro, E73)
const iPad = acha('/* ---------- padrão do site (E72');
const padrao = fatia(iPad, acha('</style>', iPad));

const iHead = acha('</head><body>');
const iMain = acha('<main', iHead);
const atual = [
  ['<li><a href="./" aria-current="page">PriceFleet</a></li>', '<li><a href="../produtos/pricefleet/">PriceFleet</a></li>'],
  ['<a class="sub" href="./" aria-current="page">PriceFleet</a>', '<a class="sub" href="../produtos/pricefleet/">PriceFleet</a>'],
];
const topo = troca(nivel(fatia(iHead + 1, iMain)), [...atual,
  ['<li><a href="../sobre/">A empresa</a></li>', '<li><a href="./" aria-current="page">A empresa</a></li>'],
  ['<a href="../sobre/">Sobre</a>', '<a href="./" aria-current="page">Sobre</a>'],
]);
const iFimMain = acha('</main>', iMain);
const iLenis = acha('<script src="https://cdn.jsdelivr.net/npm/lenis');
const rodape = troca(nivel(fatia(iFimMain + 1, iLenis)), [atual[0],
  ['<li><a href="../sobre/">Sobre</a></li>', '<li><a href="./" aria-current="page">Sobre</a></li>'],
]);
const iPadJs = acha('<script data-padrao>', iLenis);
const js = troca(fatia(iLenis, acha('/* ---------- Softwares: cores dos tokens', iLenis)), [['offset: -24', 'offset: -72']])
  + '\n' + ler('scripts.js') + '\n})();\n</script>\n' + fatia(iPadJs, acha('</body>', iPadJs)) + '\n</body>\n</html>\n';

const out = [nivel(head), base, ler('estilo.css'), ler('resp.css'), '</style><style data-padrao>', padrao, '</style>', '</head><body>', topo, ler('main.html'), rodape, js].join('\n');
const destino = join(raiz, 'sobre', 'index.html');
mkdirSync(dirname(destino), { recursive: true });
writeFileSync(destino, out);
console.log('ok', destino, out.length);
