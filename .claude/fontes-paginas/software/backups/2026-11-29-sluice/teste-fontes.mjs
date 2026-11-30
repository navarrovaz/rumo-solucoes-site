// Teste de tipografia (2026-11-29, pedido do usuário): a página Softwares e Aplicativos com a família do getsluice.framer.website
// (Hanken Grotesk nos títulos e textos, Fragment Mono nos detalhes técnicos, Doto nos rótulos de seção).
// Gera uma CÓPIA fora do que vai para o ar: .claude/fontes-paginas/software/teste-fontes/index.html
// (a publicação copia só index.html, design-system, assets e servicos; o verificador não varre .claude).
// O site continua na Geist (guia 3.1). Se o teste for aprovado, a troca no site inteiro é saída B.
//   node .claude/fontes-paginas/software/teste-fontes.mjs <raiz>
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const raiz = process.argv[2];
const aqui = dirname(fileURLToPath(import.meta.url));
let h = readFileSync(join(raiz, 'servicos', 'softwares-e-aplicativos', 'index.html'), 'utf8');

const troca = (a, b) => { if (!h.includes(a)) throw new Error('não achei: ' + a.slice(0, 80)); h = h.replace(a, b); };

// caminhos relativos passam a partir da raiz do servidor local
h = h.replaceAll('"../../', '"/').replaceAll("'../../", "'/");

troca('https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600&family=Geist+Mono:wght@400;500&display=swap',
      'https://fonts.googleapis.com/css2?family=Doto:wght@700&family=Fragment+Mono&family=Hanken+Grotesk:wght@400;500;600;700&display=swap');

troca('</style></head>', `
/* ---------- TESTE DE FONTES (não publicado): família do Sluice ---------- */
:root{--font-sans:"Hanken Grotesk",ui-sans-serif,system-ui,sans-serif;--font-mono:"Fragment Mono",ui-monospace,monospace}
h1,h2,.h2,.hx-h,.ct-h,.pq-f{font-weight:500;letter-spacing:-0.045em}
h3,.bc-tx h3,.pl h3,.lm-lb,.pp-cab span{font-weight:500}
/* a Hanken Grotesk é mais estreita que a Geist: no h1 do guia (64px) a 1ª linha do hero já fecha perto da borda, sem o token hero-wide */
.hx-h{font-size:var(--text-h1)}
.ml,.pc-lb{font-family:"Doto",var(--font-mono);font-weight:700;font-size:1.0625rem;letter-spacing:0}
.teste-fonte{position:fixed;left:16px;bottom:16px;z-index:999;padding:8px 14px;border-radius:999px;background:#0b0a08;box-shadow:inset 0 0 0 1px rgba(255,255,255,.2);font-family:"Fragment Mono",monospace;font-size:12px;color:#e7e9ea}
</style></head>`);
troca('<main id="top">', '<p class="teste-fonte">Teste: Hanken Grotesk · Fragment Mono · Doto</p>\n<main id="top">');

const destino = join(aqui, 'teste-fontes', 'index.html');
mkdirSync(dirname(destino), { recursive: true });
writeFileSync(destino, h);
console.log('ok', destino);
