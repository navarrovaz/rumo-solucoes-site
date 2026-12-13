// PriceFleet (2026-12-13): gera produtos/pricefleet/index.html, a primeira página de produto do site.
// Pedido: criar a página com tudo o que está na página do PriceFleet no portfólio de cases do usuário
// (navarrovaz.github.io/PortifolioRumo/pricefleet.html): imagens, conteúdo e blocagem, na ordem do portfólio,
// adaptada à identidade do site (preto, títulos em degradê, top headline com bolinha, card final da IA).
// Fatos: rumo-cowork/knowledge/rumo.md 6.1 e 12.5 (stack, wizard, valor residual, alçadas e resultados confirmados em 2026-12-13).
// Cores: no preto, o padrão do site (ciano nos botões, nos trechos destacados, nas top headlines e no card final);
// nas faixas claras, branco e cinza neutros e títulos 100% pretos (data-tom="neutro" no <html>, tokens.css seção 4). Sem o verde do produto. Fundos alternados como no portfólio
// (E73): hero, desafio e resultados no preto; sobre, a primeira e a terceira tela da solução e o FAQ no branco (data-surface="light");
// serviços e a segunda tela da solução no cinza claro.
// Imagens em assets/produtos/pricefleet/ (do portfólio; na tela de solicitações, nomes de clientes e usuários desfocados)
// e assets/produtos/pricefleet-concessionaria.webp (a mesma foto do card da Home).
// Base visual: a página Softwares e Aplicativos (CSS comum, menu, rodapé, scripts comuns, FAQ).
//   node .claude/fontes-paginas/pricefleet/gerar.mjs <raiz do repositório>
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { aplicarPadrao } from '../padrao/padrao.mjs';
import { join, dirname } from 'node:path';

const raiz = process.argv[2] || '.';
const sw = readFileSync(join(raiz, 'servicos', 'softwares-e-aplicativos', 'index.html'), 'utf8').replace(/\r\n/g, '\n')
  .replace(/<style data-padrao>[\s\S]*?<\/style>\n?/, '').replace(/<script data-padrao>[\s\S]*?<\/script>\n?/, ''); // o padrão do site (E72) entra de novo no fim
const trecho = (ini, fim, comFim = false, txt = sw) => {
  const a = txt.indexOf(ini), b = txt.indexOf(fim, a + ini.length);
  if (a < 0 || b < 0) throw new Error('trecho não encontrado: ' + ini);
  return txt.slice(a, comFim ? b + fim.length : b);
};

// ---------------------------------------------------------------- peças reaproveitadas de Softwares
const cssComum = trecho(':root{color-scheme:dark}', '/* ---------- S02 · hero');
const cssFaq = trecho('/* ---------- S13 · perguntas frequentes em pílulas', '/* ---------- S11 · CTA final com o formulário');
const cssRodape = trecho('/* ---------- rodapé', '/* ---------- responsivo');
const cssSluice = trecho('/* ---------- Softwares e Aplicativos (2026-11-29)', '/* 01 · hero */').replace(/^\/\* -+ Softwares[^\n]*\n/, '');
const corpo = trecho('</style></head><body>', '<header class="nav"').replace('</style></head><body>', '');
let menu = trecho('<header class="nav"', '<main id="top">').trimEnd();
let rodape = trecho('<footer>', '</footer>', true);
const jsComum = trecho('<script src="https://cdn.jsdelivr.net/npm/lenis', '/* ---------- hero: a luz de cima');
const jsCores = trecho('/* ---------- Softwares: cores dos tokens', '/* ---------- Softwares: faixa de pixels em gravata');
const jsFaq = trecho('/* ---------- perguntas frequentes ---------- */', '\n})();\n</script>');

// menu e rodapé: a página fica em produtos/pricefleet/, na mesma profundidade dos serviços; Softwares deixa de ser a página atual
const links = h => h
  .replaceAll('href="./" aria-current="page"', 'href="../../servicos/softwares-e-aplicativos/"')
  .replaceAll('href="../infraestrutura/"', 'href="../../servicos/infraestrutura/"')
  .replace(/href="\.\.\/\.\.\/produtos\/pricefleet\/">PriceFleet</g, 'href="./" aria-current="page">PriceFleet<');
menu = links(menu); rodape = links(rodape);

// ---------------------------------------------------------------- ícones (traço 1,5, padrão .ico)
const I = d => `<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
const SETA = I('<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>');
const FORA = I('<path d="M7 17 17 7"/><path d="M8 7h9v9"/>');
const ICO = {
  analise: I('<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/><path d="M8 13v-2"/><path d="M11 13V9"/><path d="M14 13v-3"/>'),
  arquitetura: I('<path d="m12 2 9 5-9 5-9-5z"/><path d="m3 12 9 5 9-5"/><path d="m3 17 9 5 9-5"/>'),
  integracoes: I('<path d="M9 2v6"/><path d="M15 2v6"/><path d="M6 8h12v4a6 6 0 0 1-12 0z"/><path d="M12 18v4"/>'),
  mais: I('<path d="M12 5v14"/><path d="M5 12h14"/>'),
};
const MAIL = 'mailto:comercial@rumosolucoes.com?subject=';
const ml = t => `<span class="micro-l rv">${t}</span>`;

// ---------------------------------------------------------------- conteúdo (portfólio; cada fato numa seção só)
const servicos = [
  ['analise', 'Análise e concepção', 'Mapeamos o mercado de locação de frotas e as principais dores operacionais. A partir da modelagem do problema, estruturamos os requisitos de negócio e projetamos uma solução focada em governança de dados e controle de margens.'],
  ['arquitetura', 'Arquitetura e desenvolvimento', 'Construímos o sistema do zero, com arquitetura escalável em React, Node.js e AWS, e um wizard que simplifica cálculos complexos, a integração de seguros e as projeções de depreciação.'],
  ['integracoes', 'Automação e integrações', 'Eliminamos tarefas manuais com integrações nativas às bases de mercado (FIPE e DataCar) e aos sistemas de gestão de frotas (Locavia e BlueFleet), para decidir em tempo real.'],
];
const desafios = [
  ['desafio-planilhas', 'Monitor com uma planilha de precificação aberta', 'Dependência de planilhas e processos manuais', 'A precificação era feita em planilhas dispersas e sujeitas a erros graves, o que dificultava a rastreabilidade e a consistência das propostas comerciais.'],
  ['desafio-decisoes', 'Gestor consulta um notebook ao lado de um carro', 'Decisões baseadas em achismo', 'Os preços saíam de tabelas engessadas ou da intuição, sem considerar a depreciação real, o valor residual futuro e os deflatores de desgaste.'],
  ['desafio-areas', 'Pátio com centenas de carros estacionados', 'Áreas da empresa desconectadas', 'Sem integração entre comercial, financeiro e operações (compra, manutenção e venda do veículo), as propostas demoravam e os prejuízos passavam despercebidos.'],
];
const solucoes = [
  ['tela-solicitacoes', 'Tela de solicitações de preço do PriceFleet, com a lista de propostas e o formulário de nova solicitação', 'Wizard de precificação', 'Um fluxo linear em seis etapas guia o usuário: Dados Gerais, Condições do Contrato, Dados do Veículo, Projeção Residual, Precificação e Revisão. Assim, nenhum dado fica de fora e nenhum custo operacional é esquecido.'],
  ['tela-valor-residual', 'Etapa de projeção residual do PriceFleet, com valores de compra, deflatores e depreciações do veículo', 'Projeção de valor residual', 'Um motor de cálculo estima a depreciação real do ativo com dados de mercado e deflatores dinâmicos, como a quilometragem contratada, o tipo de utilização e o risco de facelift do modelo.'],
  ['tela-precificacao', 'Etapa de precificação do PriceFleet, com valores do veículo, prazo, franquia de quilometragem e custos projetados', 'Simulação e alçadas', 'ROI, margem de contribuição, EBITDA e fluxo de caixa projetado entram no fechamento da proposta. Se a margem fica abaixo do limite da empresa, o sistema dispara alertas e o fluxo de aprovação dos diretores.'],
];
const resultados = [
  [90, 'Redução no tempo de elaboração de propostas'],
  [100, 'De rastreabilidade e governança das margens'],
  [23, 'Aumento na taxa de conversão de contratos'],
];
const perguntas = [
  ['Para quem o PriceFleet foi feito?', 'Para locadoras de veículos de médio e grande porte, com frotas acima de 200 veículos.'],
  ['De onde vêm os dados de mercado?', 'Da tabela FIPE e do DataCar Navigator, a plataforma de inteligência de mercado automotivo da Rumo, que analisa os anúncios de veículos por modelo, versão, ano, quilometragem e região.'],
  ['A Rumo desenvolve um sistema assim para a minha empresa?', 'Sim. O PriceFleet nasceu na fábrica de software da Rumo, que cria plataformas sob medida do zero. <a class="link" href="../../servicos/softwares-e-aplicativos/">Conheça Softwares e Aplicativos ' + SETA + '</a>'],
];

const main = `<main id="top">

<!-- S02 · Hero do produto (blocagem do portfólio): foto à esquerda (colunas 1 a 6), texto à direita (colunas 7 a 12) e acento verde do PriceFleet -->
<section class="pf-h" id="hero" aria-labelledby="hT">
  <div class="wrap pf-hg">
    <figure class="pf-hf rv"><img src="../../assets/produtos/pricefleet-concessionaria.webp" width="1200" height="800" alt="Gestor consulta o PriceFleet num notebook no salão de uma concessionária" fetchpriority="high" decoding="async"></figure>
    <div class="pf-ht">
      ${ml('Produto Rumo · PriceFleet')}
      <h1 class="pf-t rv" id="hT">Precificação inteligente que <span class="ac">maximiza a rentabilidade de frotas.</span></h1>
      <p class="pf-l rv">De planilhas e achismos para simulações financeiras em tempo real, com garantia de margem e segurança nos contratos de locação.</p>
      <div class="pf-acts rv"><a class="btn btn-primary btn-luz lg" href="${MAIL}Demonstra%C3%A7%C3%A3o%20do%20PriceFleet">Solicitar demonstração ${SETA}</a><a class="btn btn-secondary lg" href="https://pricefleet.com.br" target="_blank" rel="noopener">Conhecer o PriceFleet ${FORA}</a></div>
    </div>
  </div>
</section>

<!-- S03 · Sobre o projeto: título centrado e o texto em duas colunas -->
<section class="sec pf-so pf-claro" data-surface="light" id="sobre-o-projeto" aria-labelledby="soT">
  <div class="wrap">
    <div class="pf-cc">${ml('Sobre o projeto')}<h2 class="h2 rv" id="soT">Desenvolvemos a plataforma do zero para preencher <span class="ac">uma lacuna do mercado de locação.</span></h2></div>
    <div class="pf-so-g">
      <p class="rv">Precificar uma frota sempre foi complexo. Com bases do mercado automotivo e as variáveis de manutenção, o sistema precisa dar segurança à negociação de cada veículo, de forma rápida e automatizada.</p>
      <p class="rv">Criamos uma solução SaaS escalável, com uma jornada fluida num wizard passo a passo, que integra de ponta a ponta o comercial, o financeiro e as operações do ciclo do ativo.</p>
    </div>
  </div>
</section>

<!-- S04 · Serviços prestados: cabeçalho com título à esquerda e texto à direita; três cards com ícone no verde do produto -->
<section class="sec pf-cinza" data-surface="light" id="servicos-prestados" aria-labelledby="spT">
  <div class="wrap">
    <div class="sh"><div class="sh-t">${ml('Serviços prestados')}<h2 class="h2 rv" id="spT">As frentes que estruturaram <span class="ac">a plataforma.</span></h2></div><p class="sh-p rv">Engenharia e produto, da concepção às integrações.</p></div>
    <ul class="pf-sv">${servicos.map(([k, t, p]) => `<li class="pf-sc rv"><span class="pf-ic">${ICO[k]}</span><h3>${t}</h3><p>${p}</p></li>`).join('')}</ul>
  </div>
</section>

<!-- S05 · O desafio: três linhas com foto em preto e branco à esquerda e o número, o título e o texto à direita -->
<section class="sec" id="desafio" aria-labelledby="dsT">
  <div class="wrap">
    <div class="sh"><div class="sh-t">${ml('O desafio')}<h2 class="h2 rv" id="dsT">O gargalo das locadoras estava <span class="ac">na precificação.</span></h2></div><p class="sh-p rv">Faltava uma plataforma central e inteligente para gerenciar o ciclo dos ativos da frota.</p></div>
    <ol class="pf-ds">${desafios.map(([f, alt, t, p], i) => `<li class="pf-dl rv"><figure class="pf-df"><img src="../../assets/produtos/pricefleet/${f}.webp" width="758" height="280" alt="${alt}" loading="lazy" decoding="async"></figure><div class="pf-dt"><span class="pf-n">${String(i + 1).padStart(2, '0')}</span><h3>${t}</h3><p>${p}</p></div></li>`).join('')}</ol>
  </div>
</section>

<!-- S06 · A solução: três telas reais do sistema, cada uma na sua faixa (branco, cinza, branco, como no portfólio),
     com o texto num card branco que avança sobre a tela, alternando os lados -->
${solucoes.map(([f, alt, t, p], i) => `${i ? `<!-- S06 · A solução, tela ${i + 1} (${i % 2 ? 'cinza' : 'branco'}) -->\n` : ''}<section class="sec pf-sf ${i % 2 ? 'pf-cinza' : 'pf-claro'}" data-surface="light"${i ? '' : ' id="solucao" aria-labelledby="slT"'}${i ? ` aria-label="${t}"` : ''}>
  <div class="wrap">
    ${i ? '' : `<div class="sh"><div class="sh-t">${ml('A solução')}<h2 class="h2 rv" id="slT">Da cotação à aprovação, <span class="ac">tudo num fluxo só.</span></h2></div><p class="sh-p rv">Telas reais do PriceFleet em operação.</p></div>`}
    <article class="pf-sb${i % 2 ? ' pf-sb--e' : ''}"><div class="pf-jan rv"><span class="pf-bar" aria-hidden="true"><i></i><i></i><i></i></span><img src="../../assets/produtos/pricefleet/${f}.webp" width="894" height="455" alt="${alt}" loading="lazy" decoding="async"></div><div class="pf-cd rv"><span class="pf-n">${String(i + 1).padStart(2, '0')}</span><h3>${t}</h3><p>${p}</p></div></article>
  </div>
</section>`).join('\n\n')}

<!-- S07 · Os resultados: título, texto e foto à esquerda; três números grandes com contagem à direita (rumo.md 12.5) -->
<section class="sec pf-rs" id="resultados" aria-labelledby="rsT">
  <div class="wrap pf-rg">
    <div class="pf-re">
      ${ml('Os resultados')}
      <h2 class="h2 rv" id="rsT">Mais velocidade, controle e <span class="ac">contratos fechados.</span></h2>
      <p class="rv">O impacto de centralizar a inteligência de precificação e automatizar os cálculos, no desempenho comercial e financeiro das locadoras.</p>
      <figure class="pf-rf rv"><img src="../../assets/produtos/pricefleet/chave.webp" width="358" height="448" alt="Entrega da chave de um carro de locação" loading="lazy" decoding="async"></figure>
    </div>
    <ul class="pf-nums">${resultados.map(([n, t]) => `<li class="rv"><b class="pf-num" data-n="${n}">${n}%</b><span>${t}</span></li>`).join('')}</ul>
  </div>
</section>

<!-- S13 · Perguntas frequentes (padrão do site), sem repetir o que as seções já dizem -->
<section class="sec pf-claro" data-surface="light" id="faq" aria-labelledby="fqT">
  <div class="wrap">
    <div class="cab-e rv"><h2 class="h2" id="fqT">Perguntas <span class="ac">frequentes</span></h2><p>Não achou a sua? Escreva para o time e um especialista responde.</p><a class="link" href="mailto:comercial@rumosolucoes.com">comercial@rumosolucoes.com ${SETA}</a></div>
    <div class="faq rv">${perguntas.map(([q, a], i) => `<div class="qa"><h3><button class="qa-q" type="button" aria-expanded="false" aria-controls="fa${i}">${q}<span class="pm" aria-hidden="true">${ICO.mais}</span></button></h3><div class="qa-a" id="fa${i}" role="region"><div><p>${a}</p></div></div></div>`).join('')}</div>
  </div>
</section>

<!-- S14 · CTA final: trocado pelo card do padrão do site (padrao.mjs) -->
<section class="cs" id="contato"></section>

</main>`;

// ---------------------------------------------------------------- CSS próprio da página (só tokens)
const cssPagina = `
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
const jsPagina = `
/* ---------- PriceFleet: contagem dos resultados ---------- */
(function(){
  const nums = $$('.pf-num'); if (!nums.length || reduce || !('IntersectionObserver' in window)) return;
  nums.forEach(el => { el.textContent = '0%'; });
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; io.unobserve(e.target);
    const el = e.target, alvo = +el.dataset.n, t0 = performance.now(), dur = 1400;
    const passo = t => { const k = Math.min(1, (t - t0) / dur), v = 1 - Math.pow(1 - k, 3); el.textContent = Math.round(alvo * v) + '%'; if (k < 1) requestAnimationFrame(passo); };
    requestAnimationFrame(passo);
  }), { threshold: .4 });
  nums.forEach(el => io.observe(el));
})();
`;

// ---------------------------------------------------------------- página
const head = `<!doctype html><html lang="pt-BR" data-tom="neutro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>PriceFleet · Rumo Soluções</title>
<meta name="description" content="PriceFleet, a plataforma SaaS da Rumo que precifica a locação de frotas com valor residual projetado, simulação de ROI, margem e EBITDA e alçadas de aprovação.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="../../design-system/tokens.css">
<style>
/* PriceFleet: base da página Softwares e Aplicativos no preto da Rumo, grid de 12 colunas do .wrap (1440px), acento verde do produto no <main>. Valores em design-system/tokens.css · design system v0.8.37 */
`;

const saida = head + cssComum + '\n' + cssFaq + cssRodape + cssSluice + cssPagina + '</style></head><body>' + corpo
  + menu + '\n\n' + main + '\n\n' + rodape + '\n\n' + jsComum + jsCores + jsFaq + jsPagina + '\n})();\n</script>\n</body></html>\n';

const destino = join(raiz, 'produtos', 'pricefleet', 'index.html');
mkdirSync(dirname(destino), { recursive: true });
writeFileSync(destino, aplicarPadrao(saida, 'pricefleet')); // padrão do site (E72)
console.log('ok', destino, saida.length, 'bytes');
