// Home v2 (2026-12-09, pedido do usuário): nova Home a partir do protótipo dele no Figma
// (arquivo PROTOTIPO-SITE-RUMO-SOLUÇÕES, página MEU PROTOTIPO, prancheta 2116:173).
// Aprovada e publicada em 2026-12-11 (guia v0.8.24). Gera a cópia de teste .claude/fontes-paginas/home-v2/index.html
// e, com --producao, o index.html da raiz (o que vai para o ar):
//   node .claude/fontes-paginas/home-v2/montar.mjs <raiz> [--producao]
// Abrir em http://localhost:4173/.claude/fontes-paginas/home-v2/
//
// Ordem (protótipo): hero com foto e cartão de CTA → indicadores → serviços 3 × 2 → tradição no setor
// financeiro (mosaico, logos e depoimentos) → produtos → perguntas frequentes → notícias → CTA final → rodapé.
// Fatos: rumo-cowork/knowledge/rumo.md. Avaliações: as reais do Google que já estão na Home (S17).
import { readFileSync, writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { aplicarPadrao } from '../padrao/padrao.mjs';

const raiz = process.argv[2] || '.';
const aqui = dirname(fileURLToPath(import.meta.url));
const A = '/.claude/fontes-paginas/home-v2/';
// a fonte é a Home anterior (v0.8.23), guardada ao publicar a nova Home em 2026-12-11; o index.html da raiz agora é a própria nova Home
let h = readFileSync(join(aqui, 'fonte-home-anterior.html'), 'utf8').replace(/\r\n/g, '\n');
const troca = (a, b) => { if (!h.includes(a)) throw new Error('não achei: ' + a.slice(0, 80)); h = h.replace(a, b); };
const entre = (a, b) => { const i = h.indexOf(a), j = h.indexOf(b, i); if (i < 0 || j < 0) throw new Error('não achei: ' + a); return h.slice(i, j); };

// ---------------------------------------------------------------- cabeçalho, SEO e caminhos
troca('<head>', '<head>\n<base href="/">');
h = h.replace(/<title>[^<]*<\/title>/, '<title>Outsourcing de TI e Desenvolvimento de Software | Rumo Soluções</title>\n<meta name="description" content="Desde 1997, a Rumo oferece terceirização de profissionais de TI, infraestrutura, cibersegurança, desenvolvimento de software, aplicativos e inteligência artificial.">');
h = h.replaceAll('href="#', 'href="' + A + '#');

// ---------------------------------------------------------------- blocos que continuam
const s13 = entre('<!-- S13 · Perguntas frequentes -->', '<!-- S14');
const s12 = entre('  <!-- S12 · Conteúdo -->', '</div>\n\n<!-- S13');
let s14 = entre('<!-- S14 · CTA final -->', '</main>');
s14 = s14.replace(/<h2 class="h2 rv" id="ctaT">[\s\S]*?<\/h2>/, '<h2 class="h2 rv" id="ctaT">Não estamos presentes<br>apenas na entrega.<br><span class="tone">Estamos presentes na continuidade.</span></h2>');

// ---------------------------------------------------------------- peças
// Inter itálico 600, só para a 2ª linha do título do card Quem somos (E49)
troca('Plus+Jakarta+Sans:wght@500&display=swap">', 'Plus+Jakarta+Sans:wght@500&display=swap"> <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@1,600&display=swap">');
const SETA = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>';
// selos reais do rodapé, reaproveitados na seção de diferenciais
const SELO = alt => ((h.match(new RegExp('<img src="data:[^"]+"[^>]*alt="' + alt + '"[^>]*>')) || [''])[0]);
// selo Microsoft Partner enviado pelo usuário em 2026-12-11 (Group 6.svg), em linha
// selo oficial Microsoft Partner (SVG do usuário, 2026-12-11) como imagem: as cores são da marca Microsoft, não da paleta da Rumo, como nos demais selos
const MSP = '<img class="df-msp" src="assets/home/microsoft-partner.svg" alt="Selo Microsoft Partner" width="151" height="214" loading="lazy" decoding="async">';
const ico = d => `<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
const I = {
  equipe: '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
  servidor: '<rect x="2" y="2" width="20" height="8" rx="2"/><rect x="2" y="14" width="20" height="8" rx="2"/><path d="M6 6h.01"/><path d="M6 18h.01"/>',
  escudo: '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
  codigo: '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
  celular: '<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M12 18h.01"/>',
  ia: '<path d="M12 8V4H8"/><rect x="4" y="8" width="16" height="12" rx="2"/><path d="M2 14h2"/><path d="M20 14h2"/><path d="M15 13v2"/><path d="M9 13v2"/>',
  ant: '<path d="m15 18-6-6 6-6"/>', prox: '<path d="m9 18 6-6-6-6"/>',
  aspas: '<path d="M16 3a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2 1 1 0 0 1 1 1v1a2 2 0 0 1-2 2 1 1 0 0 0-1 1v2a1 1 0 0 0 1 1 6 6 0 0 0 6-6V5a2 2 0 0 0-2-2z"/><path d="M5 3a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2 1 1 0 0 1 1 1v1a2 2 0 0 1-2 2 1 1 0 0 0-1 1v2a1 1 0 0 0 1 1 6 6 0 0 0 6-6V5a2 2 0 0 0-2-2z"/>',
  selo: '<path d="M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76Z"/><path d="m9 12 2 2 4-4"/>',
  coracao: '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
  parceria: '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.47 6.47a1 1 0 1 0 3-3"/><path d="M3 4h8"/>',
  premio: '<circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/>',
  ok: '<path d="M20 6 9 17l-5-5"/>', video: '<path d="m16 13 5.223 3.482a.5.5 0 0 0 .777-.416V7.87a.5.5 0 0 0-.752-.432L16 10.5"/><rect x="2" y="6" width="14" height="12" rx="2"/>',
};

const servicos = [
  ['outsourcing', I.equipe, 'Outsourcing de TI', 'Profissionais e squads de tecnologia alocados com corresponsabilidade operacional, sem vínculo trabalhista com a sua empresa.', 'servicos/terceirizacao/'],
  ['infraestrutura', I.servidor, 'Infraestrutura', 'Suporte técnico, nuvem, redes e servidores com uma equipe especializada, por hora ou por projeto.', 'contato/'],
  ['ciberseguranca', I.escudo, 'Cibersegurança', 'Auditorias, testes de invasão e correção de vulnerabilidades, com processos em conformidade com a LGPD.', 'contato/'],
  ['software', I.codigo, 'Desenvolvimento de software', 'Sistemas web, portais corporativos, modernização de sistemas legados e integrações entre sistemas.', 'servicos/softwares-e-aplicativos/'],
  ['aplicativos', I.celular, 'Aplicativos', 'Aplicativos Android e iOS, nativos ou híbridos, integrados aos sistemas da sua empresa.', 'servicos/softwares-e-aplicativos/'],
  ['ia', I.ia, 'Inteligência artificial', 'A Rumo AI implementa e gerencia agentes de IA integrados a ERPs e CRMs, sem parar a operação.', 'servicos/inteligencia-artificial/'],
];

// Desafios (blocagem de referência: lista numerada, desafio → solução → serviço); fatos da seção 5 da base
const desafios = [
  ['Projetos atrasados porque o time interno não dá conta', 'Profissionais e squads de TI alocados do júnior ao sênior, com a Rumo acompanhando a entrega no dia a dia.', 'Outsourcing de TI', 'servicos/terceirizacao/'],
  ['Sistema legado que segura a operação e trava a evolução', 'Modernização e refatoração de sistemas legados, com integrações entre sistemas, microsserviços e APIs.', 'Softwares e Aplicativos', 'servicos/softwares-e-aplicativos/'],
  ['Ambiente instável, incidentes frequentes e brechas de segurança', 'Suporte 24/7 com monitoramento preventivo, correção de vulnerabilidades e conformidade com a LGPD.', 'Infraestrutura e Cibersegurança', 'contato/'],
  ['Inteligência artificial que não sai do piloto nem conversa com seus sistemas', 'Agentes de IA integrados a ERPs e CRMs, sem reestruturar a infraestrutura nem parar a operação.', 'Rumo AI', 'servicos/inteligencia-artificial/'],
  ['Problema definido, mas o caminho ainda está em aberto', 'Diagnóstico técnico gratuito para mapear gargalos, riscos e o tamanho ideal de equipe antes de contratar.', 'Diagnóstico gratuito', 'contato/'],
];

const clientes = [['mercantil', 'Banco Mercantil'], ['santander', 'Santander'], ['bs2', 'Banco BS2'], ['ole-consignado', 'Olé Consignado'], ['grupo-barigui', 'Grupo Barigui'], ['carbel', 'Carbel']];

// Avaliações reais do perfil da Rumo no Google, de clientes, como estão na S17 da Home (fotos com autorização, 2026-11-30)
const depo = [
  ['maria-eduarda-q', 'Maria Eduarda Q.', 'Sou muito bem atendida em todas as minhas demandas, possuem profissionais atenciosos e muito bem qualificados, recomendo.'],
  ['antonio-f', 'Antonio F.', 'Muito bom! Empresa séria, altamente focada nos seus clientes e funcionários e com muita transparência nas suas atitudes e decisões.'],
  ['guilherme-m', 'Guilherme M.', 'Empresa competente de total qualidade e confiabilidade... Funcionários educados e comprometidos.'],
];

// ---------------------------------------------------------------- seções novas
// logotipo da Rumo, o mesmo SVG do menu do site, reaproveitado no hero
const logoRumo = h.match(/<a class="logo"[^>]*>(<svg[\s\S]*?<\/svg>)/)[1].replace('role="img" aria-label="Rumo Soluções"', 'aria-hidden="true" focusable="false"');

const novas = `<!-- S01 · Hero (proposta do Claude, 2026-12-09), na linguagem das páginas de Softwares e de IA:
     foto do profissional em tela cheia; rótulo mono com o ícone 3 × 3; título largo em peso 500 com a parte azul; botões lg
     à esquerda e subtítulo à direita, no grid de 12 colunas; marcas de canto da página de IA
     nas laterais do rosto. O hero tem a altura da área visível, e tudo aparece ao abrir. -->
<section class="hp" id="hero" aria-labelledby="hpT">
  <div class="hp-foto" aria-hidden="true"><img src="${A}img/hero-dev.webp" alt="" width="1920" height="1008" fetchpriority="high"></div>
  <div class="hp-veil" aria-hidden="true"></div>
  <div class="hp-cantos" aria-hidden="true"><div class="wrap"><i></i><i></i><i></i><i></i></div></div>
  <div class="wrap hp-in">
    <!-- textos na diagramação do hero da página Softwares e Aplicativos (.ml, .hx-bl, .hx-h, .hx-pe): rótulo mono com o ícone 3 × 3,
         título largo em duas linhas sem quebra, e embaixo um grid de 12 colunas com a largura exata do título:
         botões nas colunas 1 a 6 e subtítulo nas colunas 8 a 12, terminando junto com o fim do título. -->
    <span class="hp-ml"><svg class="ml-i" viewBox="0 0 13 13" aria-hidden="true"><path class="a" d="M0 0h3v3H0zM10 0h3v3h-3zM5 5h3v3H5zM0 10h3v3H0zM10 10h3v3h-3z"/><path class="b" d="M5 0h3v3H5zM0 5h3v3H0zM10 5h3v3h-3zM5 10h3v3H5z"/></svg>Desde 1997, terceirização de profissionais de TI</span>
    <div class="hp-bl">
      <h1 class="hp-h" id="hpT"><span>Profissionais de <em class="azul">tecnologia para a sua operação</em></span> <span><em class="azul">não parar nunca mais!</em></span></h1>
      <div class="hp-pe">
        <div class="hp-acts"><a class="btn btn-primary btn-luz lg" href="contato/">Solicitar proposta <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg></a><a class="btn btn-secondary lg" href="mailto:comercial@rumosolucoes.com?subject=Terceiriza%C3%A7%C3%A3o%20de%20TI">Fale com um especialista</a></div>
        <p class="hp-p">Atendemos empresas de todos os segmentos, do projeto mais simples ao mais complexo, com profissionais de TI do júnior ao sênior, alocados por período ou por projeto.</p>
      </div>
    </div>
  </div>
</section>

<!-- Indicadores (modelo da página de IA: três números com fio no topo) -->
<!-- faixa logo abaixo do hero: o mesmo slider da stack (bloco escuro, divisórias, 56 s por volta), agora com os 16 perfis do portfólio
     de especialistas (rumo-cowork/knowledge/rumo.md 5.1), cada um com um emblema de cor viva da paleta dm-* (o mesmo desenho da faixa de 2026-11-30); sem legenda -->
<!-- S24 · Faixa de perfis profissionais -->
<section class="stack hp-stack" aria-label="Profissionais disponíveis">
  <div class="wrap"><div class="marquee" role="region" aria-label="Profissionais disponíveis"><div class="track"><div class="set"><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#0A77D6" fill-opacity=".18"/><g fill="none" stroke="#0A77D6" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m9.5 8.5-3.5 3.5 3.5 3.5M14.5 8.5l3.5 3.5-3.5 3.5"/></g></svg>Engenheiro de Software</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#6366F1" fill-opacity=".18"/><g fill="none" stroke="#6366F1" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m12 5.5 6.5 3.2L12 12 5.5 8.7z"/><path d="m5.5 12 6.5 3.3 6.5-3.3"/><path d="m5.5 15.3 6.5 3.2 6.5-3.2"/></g></svg>Arquiteto de Software</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#14B8A6" fill-opacity=".18"/><g fill="none" stroke="#14B8A6" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="8.5" y="5" width="7" height="14" rx="1.6"/><path d="M11 16.5h2"/></g></svg>Desenvolvedor Mobile</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#F59E0B" fill-opacity=".18"/><g fill="none" stroke="#F59E0B" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="6" width="14" height="12" rx="1.6"/><path d="M5 9.5h14"/><path d="M7.5 7.8h.01"/></g></svg>Desenvolvedor Front-end</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#10B981" fill-opacity=".18"/><g fill="none" stroke="#10B981" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="5.5" width="12" height="5" rx="1.2"/><rect x="6" y="13.5" width="12" height="5" rx="1.2"/><path d="M8.5 8h.01M8.5 16h.01"/></g></svg>Desenvolvedor Back-end</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#820AD1" fill-opacity=".18"/><g fill="none" stroke="#820AD1" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="6.5" y="9" width="11" height="8.5" rx="2"/><path d="M12 6.5V9M10 13h.01M14 13h.01"/><circle cx="12" cy="5.6" r="1"/></g></svg>Desenvolvedor de RPA</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#0A77D6" fill-opacity=".18"/><g fill="none" stroke="#0A77D6" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="5" width="5" height="5" rx="1"/><rect x="14" y="14" width="5" height="5" rx="1"/><path d="M7.5 10v4.5H14"/></g></svg>Analista de Sistemas</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#10B981" fill-opacity=".18"/><g fill="none" stroke="#10B981" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="6.5"/><path d="m9 12.2 2.1 2.1 4-4.2"/></g></svg>Analista de Testes (QA)</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#F59E0B" fill-opacity=".18"/><g fill="none" stroke="#F59E0B" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17.5v-4M12 17.5v-10M17 17.5v-7"/></g></svg>Analista de BI</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#6366F1" fill-opacity=".18"/><g fill="none" stroke="#6366F1" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8h7M9 12h9M6 16h5"/></g></svg>Gerente de Projetos</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#14B8A6" fill-opacity=".18"/><g fill="none" stroke="#14B8A6" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M17 9.5a5.5 5.5 0 0 0-9.6-1.8M7 14.5a5.5 5.5 0 0 0 9.6 1.8"/><path d="M7.2 5v2.9h2.9M16.8 19v-2.9h-2.9"/></g></svg>Scrum Master</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#E11D48" fill-opacity=".18"/><g fill="none" stroke="#E11D48" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="6.3"/><circle cx="12" cy="12" r="2.6"/></g></svg>Agile Coach</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#0A77D6" fill-opacity=".18"/><g fill="none" stroke="#0A77D6" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="7" r="1.8"/><circle cx="7" cy="16.5" r="1.8"/><circle cx="17" cy="16.5" r="1.8"/><path d="M11 8.6 8 15M13 8.6l3 6.4M8.8 16.5h6.4"/></g></svg>Administrador de Redes</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#820AD1" fill-opacity=".18"/><g fill="none" stroke="#820AD1" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M8.6 17h7.3a3.1 3.1 0 0 0 .4-6.2 4.3 4.3 0 0 0-8.3 1A2.7 2.7 0 0 0 8.6 17z"/></g></svg>Especialista em Cloud</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#F59E0B" fill-opacity=".18"/><g fill="none" stroke="#F59E0B" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 14v-2a5.5 5.5 0 0 1 11 0v2"/><rect x="5.5" y="13" width="3" height="4.5" rx="1"/><rect x="15.5" y="13" width="3" height="4.5" rx="1"/></g></svg>Suporte Técnico</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#10B981" fill-opacity=".18"/><g fill="none" stroke="#10B981" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="7.5" rx="5.5" ry="2"/><path d="M6.5 7.5v9c0 1.1 2.5 2 5.5 2s5.5-.9 5.5-2v-9M6.5 12c0 1.1 2.5 2 5.5 2s5.5-.9 5.5-2"/></g></svg>DBA</span></div><div class="set" aria-hidden="true"><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#0A77D6" fill-opacity=".18"/><g fill="none" stroke="#0A77D6" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m9.5 8.5-3.5 3.5 3.5 3.5M14.5 8.5l3.5 3.5-3.5 3.5"/></g></svg>Engenheiro de Software</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#6366F1" fill-opacity=".18"/><g fill="none" stroke="#6366F1" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m12 5.5 6.5 3.2L12 12 5.5 8.7z"/><path d="m5.5 12 6.5 3.3 6.5-3.3"/><path d="m5.5 15.3 6.5 3.2 6.5-3.2"/></g></svg>Arquiteto de Software</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#14B8A6" fill-opacity=".18"/><g fill="none" stroke="#14B8A6" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="8.5" y="5" width="7" height="14" rx="1.6"/><path d="M11 16.5h2"/></g></svg>Desenvolvedor Mobile</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#F59E0B" fill-opacity=".18"/><g fill="none" stroke="#F59E0B" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="6" width="14" height="12" rx="1.6"/><path d="M5 9.5h14"/><path d="M7.5 7.8h.01"/></g></svg>Desenvolvedor Front-end</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#10B981" fill-opacity=".18"/><g fill="none" stroke="#10B981" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="5.5" width="12" height="5" rx="1.2"/><rect x="6" y="13.5" width="12" height="5" rx="1.2"/><path d="M8.5 8h.01M8.5 16h.01"/></g></svg>Desenvolvedor Back-end</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#820AD1" fill-opacity=".18"/><g fill="none" stroke="#820AD1" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="6.5" y="9" width="11" height="8.5" rx="2"/><path d="M12 6.5V9M10 13h.01M14 13h.01"/><circle cx="12" cy="5.6" r="1"/></g></svg>Desenvolvedor de RPA</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#0A77D6" fill-opacity=".18"/><g fill="none" stroke="#0A77D6" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="5" width="5" height="5" rx="1"/><rect x="14" y="14" width="5" height="5" rx="1"/><path d="M7.5 10v4.5H14"/></g></svg>Analista de Sistemas</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#10B981" fill-opacity=".18"/><g fill="none" stroke="#10B981" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="6.5"/><path d="m9 12.2 2.1 2.1 4-4.2"/></g></svg>Analista de Testes (QA)</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#F59E0B" fill-opacity=".18"/><g fill="none" stroke="#F59E0B" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17.5v-4M12 17.5v-10M17 17.5v-7"/></g></svg>Analista de BI</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#6366F1" fill-opacity=".18"/><g fill="none" stroke="#6366F1" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8h7M9 12h9M6 16h5"/></g></svg>Gerente de Projetos</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#14B8A6" fill-opacity=".18"/><g fill="none" stroke="#14B8A6" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M17 9.5a5.5 5.5 0 0 0-9.6-1.8M7 14.5a5.5 5.5 0 0 0 9.6 1.8"/><path d="M7.2 5v2.9h2.9M16.8 19v-2.9h-2.9"/></g></svg>Scrum Master</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#E11D48" fill-opacity=".18"/><g fill="none" stroke="#E11D48" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="6.3"/><circle cx="12" cy="12" r="2.6"/></g></svg>Agile Coach</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#0A77D6" fill-opacity=".18"/><g fill="none" stroke="#0A77D6" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="7" r="1.8"/><circle cx="7" cy="16.5" r="1.8"/><circle cx="17" cy="16.5" r="1.8"/><path d="M11 8.6 8 15M13 8.6l3 6.4M8.8 16.5h6.4"/></g></svg>Administrador de Redes</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#820AD1" fill-opacity=".18"/><g fill="none" stroke="#820AD1" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M8.6 17h7.3a3.1 3.1 0 0 0 .4-6.2 4.3 4.3 0 0 0-8.3 1A2.7 2.7 0 0 0 8.6 17z"/></g></svg>Especialista em Cloud</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#F59E0B" fill-opacity=".18"/><g fill="none" stroke="#F59E0B" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 14v-2a5.5 5.5 0 0 1 11 0v2"/><rect x="5.5" y="13" width="3" height="4.5" rx="1"/><rect x="15.5" y="13" width="3" height="4.5" rx="1"/></g></svg>Suporte Técnico</span><span class="tech"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1.5" y="1.5" width="21" height="21" rx="5.5" fill="#10B981" fill-opacity=".18"/><g fill="none" stroke="#10B981" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="7.5" rx="5.5" ry="2"/><path d="M6.5 7.5v9c0 1.1 2.5 2 5.5 2s5.5-.9 5.5-2v-9M6.5 12c0 1.1 2.5 2 5.5 2s5.5-.9 5.5-2"/></g></svg>DBA</span></div></div></div></div>
</section>

<!-- Quem somos: card claro sobre o preto (saída B, guia v0.8.14, E49), na composição da referência do usuário:
     rótulo e título "Sobre a Rumo" (2ª linha em itálico 600) à esquerda; dois parágrafos e um link à direita. Fatos de rumo-cowork/knowledge/rumo.md -->
<!-- S25 · Quem somos -->
<section class="qs" id="sobre" aria-labelledby="qsT">
  <canvas class="qs-px" id="pxQs" aria-hidden="true"></canvas>
  <div class="wrap">
    <div class="qs-card rv">
      <div class="qs-l">
        <span class="qs-ml">Quem somos</span>
        <h2 class="qs-h" id="qsT">Sobre a<br><em>Rumo</em></h2>
      </div>
      <div class="qs-r">
        <p>Somos uma empresa brasileira de tecnologia, com sede em Lagoa Santa, Minas Gerais, e quase três décadas de trajetória. Começamos com serviços de mainframe e hoje operamos sistemas de missão crítica nos bastidores de grandes empresas.</p>
        <p>Fomos fábrica de software de seguradora e de banco, criamos produtos próprios e, em 2025, lançamos a Rumo AI. A missão segue a mesma: melhorar negócios através das pessoas com tecnologia.</p>
        <a class="qs-link" href="#servicos">Conheça nossos serviços ${SETA}</a>
      </div>
    </div>
  </div>
</section>

<!-- Desafios: título e lista numerada; cada linha leva ao serviço que resolve o desafio -->
<!-- S26 · Desafios -->
<section class="sec ds" id="desafios" aria-labelledby="dsT">
  <div class="wrap">
    <div class="shead rv">
      <div class="l"><h2 class="h2 ds-h" id="dsT">Seja qual for o desafio,<br><span class="ac">a Rumo resolve.</span></h2></div>
      <div class="r ds-r"><p class="lead">Cada operação tem um gargalo diferente. Encontre o seu na lista e veja qual frente da Rumo atua, do profissional alocado ao diagnóstico gratuito.</p></div>
    </div>
    <ol class="ds-lista">
${desafios.map(([t, p, tag, href], i) => `      <li class="rv"><a class="ds-it" href="${href}">
        <span class="ds-n">${String(i + 1).padStart(2, '0')}</span>
        <span class="ds-t">${t}</span>
        <span class="ds-p">${p}</span>
        <span class="ds-acao"><span class="ds-tag">${tag}</span><span class="ds-seta">${SETA}</span></span>
      </a></li>`).join(String.fromCharCode(10))}
    </ol>
  </div>
</section>

<!-- Serviços: 3 blocos por fileira, 2 fileiras -->
<!-- S27 · Serviços em grade -->
<section class="sec sv" id="servicos" aria-labelledby="svT">
  <div class="wrap">
    <div class="cab rv">
      <h2 class="h2" id="svT">Nossos serviços</h2>
      <p class="lead">Do profissional alocado ao agente de inteligência artificial, com a mesma Rumo do primeiro contato à sustentação.</p>
    </div>
    <div class="sv-grid">
${servicos.map(([id, ic, t, p, href]) => `      <a class="sv-card lz rv" id="${id}" href="${href}">
        <span class="sv-top"><span class="sv-ico sv-ico--${id}">${ico(ic)}</span><h3 class="sv-t">${t}</h3></span>
        <p>${p}</p>
        <span class="link">Saber mais ${SETA}</span>
      </a>`).join('\n')}
    </div>
  </div>
</section>

<!-- Diferenciais (referência de 2026-12-11): título à esquerda, 3 quadros contornados com a pílula do tipo e o selo no centro, 3 cards com ícone embaixo -->
<!-- S28 · Certificações e parcerias -->
<section class="sec df" id="diferenciais" aria-labelledby="dfT">
  <div class="wrap">
    <h2 class="h2 df-h rv" id="dfT">Certificações e parcerias que sustentam o mesmo padrão de qualidade <span class="ac">em cada projeto que entregamos.</span></h2>
    <div class="df-quadros">
      <figure class="df-q rv"><span class="df-giro" aria-hidden="true"></span><span class="df-pill">Certificação</span>${SELO('Selo NBR ISO 9001:2015')}</figure>
      <figure class="df-q rv"><span class="df-giro" aria-hidden="true"></span><span class="df-pill">Certificação</span>${SELO('Selo Great Place to Work')}</figure>
      <figure class="df-q rv"><span class="df-giro" aria-hidden="true"></span><span class="df-pill">Parceria</span>${MSP}</figure>
    </div>
    <div class="df-grid">
      <div class="df-card rv"><span class="sv-ico">${ico(I.selo)}</span><div><h3>ISO 9001:2015</h3><p>Certificação internacional de gestão da qualidade em projetos de TI, sustentação de sistemas e alocação de profissionais, com melhoria contínua pelo ciclo PDCA.</p></div></div>
      <div class="df-card rv"><span class="sv-ico">${ico(I.coracao)}</span><div><h3>Great Place to Work</h3><p>Há 4 anos consecutivos entre as melhores empresas para trabalhar, com presença nos rankings do GPTW em Minas Gerais e no Brasil.</p></div></div>
      <div class="df-card rv"><span class="sv-ico">${ico(I.parceria)}</span><div><h3>Microsoft Partner</h3><p>Somos parceiros da Microsoft, com equipe técnica certificada em arquitetura, desenvolvimento e cloud.</p></div></div>
    </div>
  </div>
</section>

<!-- Tradição no setor financeiro: mosaico de fotos, empresas que confiam na Rumo e avaliações reais em slider -->
<!-- S29 · Tradição no setor financeiro -->
<section class="sec td" id="tradicao" aria-labelledby="tdT">
  <div class="wrap">
    <div class="shead rv">
      <div class="l"><h2 class="h2" id="tdT">Tradição no setor<br><span class="tone">financeiro privado.</span></h2></div>
      <div class="r"><p class="lead">Bancos, fintechs e seguradoras confiam à Rumo a sustentação de sistemas que não podem parar.</p></div>
    </div>
    <div class="td-mosaico rv" aria-hidden="true">
      <figure class="td-a"><img src="${A}img/predio.webp" alt="" loading="lazy" decoding="async"></figure>
      <div class="td-col">
        <figure><img src="${A}img/reuniao.webp" alt="" loading="lazy" decoding="async"></figure>
        <figure><img src="${A}img/pagamento.webp" alt="" loading="lazy" decoding="async"></figure>
      </div>
      <div class="td-col td-col-r">
        <figure><img src="${A}img/datacenter.webp" alt="" loading="lazy" decoding="async"></figure>
        <figure><img src="${A}img/codigo.webp" alt="" loading="lazy" decoding="async"></figure>
      </div>
    </div>

    <h3 class="td-sub rv">Empresas que confiam na Rumo</h3>
    <div class="stack td-clientes rv"><div class="marquee" role="region" aria-label="Empresas que confiam na Rumo"><div class="track">${[0, 1].map(k => `<div class="set"${k ? ' aria-hidden="true"' : ''}>${clientes.map(([f, n]) => `<span class="tech td-cli"><img src="assets/clientes/${f}.png" alt="${k ? '' : n}" width="155" height="36" loading="lazy" decoding="async"></span>`).join('')}</div>`).join('')}</div></div></div>

    <div class="td-prova">
      <div class="td-num lz rv">
        <p><span class="big">+<span data-conta="70000" data-milhar>70.000</span></span><span class="leg">demandas técnicas entregues com SLA de missão crítica</span></p>
        <p class="td-num2"><b>&lt; 2%</b><span>de taxa de erro em toda a operação</span></p>
      </div>
      <div class="td-dep lz rv" id="depoimentos" aria-roledescription="carrossel" aria-label="Avaliações de clientes no Google">
        <div class="td-dep-top">
          <span class="td-aspas" aria-hidden="true">${ico(I.aspas)}</span>
          <div class="td-setas">
            <button class="td-seta" type="button" data-dir="-1" aria-label="Avaliação anterior">${ico(I.ant)}</button>
            <button class="td-seta" type="button" data-dir="1" aria-label="Próxima avaliação">${ico(I.prox)}</button>
          </div>
        </div>
        <div class="td-slides" aria-live="polite">
${depo.map(([f, n, t], i) => `          <figure class="td-slide${i ? '' : ' on'}" aria-roledescription="slide" aria-label="${i + 1} de ${depo.length}"${i ? ' hidden' : ''}>
            <blockquote>${t}</blockquote>
            <figcaption><img src="assets/avaliacoes/${f}.jpg" alt="" width="48" height="48" loading="lazy" decoding="async"><span><b>${n}</b><span>Avaliação no Google <span class="td-est" aria-label="5 de 5 estrelas">★★★★★</span></span></span></figcaption>
          </figure>`).join('\n')}
        </div>
      </div>
    </div>
  </div>
</section>

<!-- Produtos próprios: dois cards lado a lado e um largo -->
<!-- S30 · Produtos próprios -->
<section class="sec pd" id="produtos" aria-labelledby="pdT">
  <div class="wrap">
    <div class="cab rv">
      <h2 class="h2" id="pdT">Nossos produtos</h2>
      <p class="lead">Produtos que a Rumo concebe, desenvolve e sustenta, com clientes ativos em diferentes setores.</p>
    </div>
    <div class="pd-grid">
      <article class="pd-card lz rv">
        <!-- foto enviada pelo usuário em 2026-12-11 (não é foto da Rumo; confirmar licença), com o tratamento dark da 7.2 -->
        <div class="pd-foto pd-foto--dark"><img src="assets/produtos/pricefleet-concessionaria.webp" alt="Gestor consulta um notebook entre carros numa loja de veículos" width="1200" height="800" loading="lazy" decoding="async"></div>
        <div class="pd-txt">
          <span class="micro pd-tag">PriceFleet · Locadoras de veículos</span>
          <h3 class="pd-t">Preço de locação calculado com dados financeiros reais</h3>
          <p>Precificação baseada no valor residual projetado do veículo, com simulação de ROI, margem, fluxo de caixa e EBITDA.</p>
          <a class="btn btn-secondary lg" href="https://pricefleet.com.br" target="_blank" rel="noopener">Conhecer o PriceFleet ${SETA}</a>
        </div>
      </article>
      <article class="pd-card lz rv">
        <!-- peça do SGAE enviada pelo usuário em 2026-12-11 (v0.8.22, E57) -->
        <div class="pd-foto"><img src="assets/produtos/sgae-cobertura.webp" alt="SGAE: cobertura administrativa completa do saneamento, com o app de leitura de hidrômetros no celular" width="1920" height="1080" loading="lazy" decoding="async"></div>
        <div class="pd-txt">
          <span class="micro pd-tag">SGAE · Saneamento básico</span>
          <h3 class="pd-t">Faturamento de água e esgoto no mesmo dia da leitura</h3>
          <p>Plataforma web e mobile para autarquias e concessionárias, com app offline que comprova a leitura do hidrômetro por foto e GPS, agência virtual no WhatsApp e almoxarifado inteligente.</p>
          <a class="btn btn-secondary lg" href="contato/">Falar sobre o SGAE ${SETA}</a>
        </div>
      </article>
      <!-- DataCar Navigator: fatos enviados pelo usuário em 2026-12-11 (ainda por registrar em rumo.md 6.6) -->
      <article class="pd-card pd-largo lz rv">
        <div class="pd-txt">
          <span class="micro pd-tag">DataCar · Inteligência de mercado automotivo</span>
          <h3 class="pd-t">O mercado de veículos lido anúncio por anúncio, região por região</h3>
          <p>Monitora anúncios e analisa preços por marca, modelo, versão, ano, quilometragem e região, com projeção de revenda, giro de estoque e indicadores de oferta e demanda. Para locadoras, concessionárias, revendas e gestores de frota, e integrado ao PriceFleet.</p>
          <a class="btn btn-secondary lg" href="https://www.datacarnavigator.com.br" target="_blank" rel="noopener">Conhecer o DataCar ${SETA}</a>
        </div>
        <!-- peça do DataCar enviada pelo usuário em 2026-12-11 (v0.8.23, E58) -->
        <div class="pd-foto"><img src="assets/produtos/datacar-precificacao.webp" alt="DataCar: simplifique toda a análise de precificação dos veículos da sua frota, com base em anúncios da internet" width="1098" height="644" loading="lazy" decoding="async"></div>
      </article>
    </div>
  </div>
</section>

`;

const ini = h.indexOf('<!-- S01 · Hero -->'), fim = h.indexOf('</main>');
if (ini < 0 || fim < 0) throw new Error('não achei o main');
h = h.slice(0, ini) + novas + s13 + '<div class="divider"></div>\n<div id="darkFlow">\n' + s12 + '</div>\n\n<div class="divider"></div>\n' + s14 + h.slice(fim);

// ---------------------------------------------------------------- JS da Home atual que dependia do hero antigo
troca("(function net(){\n  const cv = $('#net')", "(function net(){\n  if (!document.getElementById('net')) return;\n  const cv = $('#net')");
h = h.replace(/  tl\.from\('\.hero \.pill'[\s\S]*?\.from\('\.hud'[^\n]*\n/, "  tl.from('.hp-ml, .hp-h, .hp-pe', { y: 24, opacity: 0, duration: .8, stagger: .09 });\n");
troca("gsap.to('#heroBg', { yPercent: 18, ease: 'none', scrollTrigger: { trigger: '#hero'", "gsap.to('.hp-foto img', { yPercent: 10, ease: 'none', scrollTrigger: { trigger: '#hero'");

// ---------------------------------------------------------------- CSS
troca('</style></head>', `
/* ---------- HOME V2 (não publicada): protótipo do usuário no Figma ---------- */
body{margin:0}
.cab{display:flex;flex-direction:column;align-items:center;gap:20px;text-align:center;max-width:720px;margin:0 auto}
.cab .lead{max-width:640px}
.lz{position:relative;isolation:isolate}
.lz::after{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;background:radial-gradient(280px circle at var(--mx,50%) var(--my,50%),var(--color-light-core),var(--color-light-near) 28%,rgb(0 172 229 / .12) 50%,transparent 70%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none;opacity:0;transition:opacity var(--dur-base) var(--ease-out);z-index:3}
.lz:hover::after{opacity:1}

/* hero */
/* Hero proposto: tela cheia na altura visível (mínimo 760 px, para o texto nunca subir até o rosto).
   Foto: hero-v3-larga.webp (a foto da prancheta com as laterais de fundo desfocado estendidas), presa no topo e centralizada,
   então o rosto fica no centro e a cabeça sempre abaixo do menu. Degradê preto da metade para baixo, onde fica o texto. */
.hp{position:relative;height:100vh;height:100svh;min-height:760px;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:48px;overflow:hidden;isolation:isolate;background:var(--bg)}
/* foto (hero-dev.webp, 1920 × 1008): começa colada na base do menu, presa no topo; o que sobra embaixo já é a área escura da própria foto */
.hp-foto{position:absolute;inset:72px 0 0;z-index:-3}
.hp-foto img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 0}
.hp-veil{position:absolute;inset:72px 0 0;z-index:-2;pointer-events:none;background:linear-gradient(180deg,rgb(5 5 5 / 0) 0,rgb(5 5 5 / 0) 52%,rgb(5 5 5 / .7) 70%,var(--bg) 90%)}
/* marcas de canto, como no hero da página de IA */
.hp-cantos{position:absolute;inset:96px 0 24px;z-index:-1;pointer-events:none}
.hp-cantos .wrap{position:relative;height:100%}
.hp-cantos i{position:absolute;width:13px;height:13px}
.hp-cantos i::before,.hp-cantos i::after{content:"";position:absolute;background:rgb(255 255 255 / .4)}
.hp-cantos i::before{left:6px;top:0;width:1px;height:13px}
.hp-cantos i::after{top:6px;left:0;height:1px;width:13px}
.hp-cantos i:nth-child(1){left:var(--gut);top:0;transform:translate(-6px,-6px)}
.hp-cantos i:nth-child(2){right:var(--gut);top:0;transform:translate(6px,-6px)}
.hp-cantos i:nth-child(3){left:var(--gut);bottom:0;transform:translate(-6px,6px)}
.hp-cantos i:nth-child(4){right:var(--gut);bottom:0;transform:translate(6px,6px)}
/* textos: a mesma diagramação do hero de Softwares e Aplicativos. O bloco tem a largura do título (fit-content);
   o grid de baixo ocupa exatamente essa largura (width 0 + min-width 100%), então o subtítulo termina onde o título termina. */
.hp-in{width:100%}
.hp-ml{display:inline-flex;align-items:center;gap:10px;font-family:var(--font-mono);font-weight:500;font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);color:var(--fg-muted)}
.hp-ml .ml-i{animation:hpGira var(--dur-slow) var(--ease-out) .9s both}
.hp-ml:hover .ml-i{transform:rotate(180deg)}
@keyframes hpGira{from{transform:rotate(0)}to{transform:rotate(90deg)}}
.hp-bl{width:fit-content;max-width:100%}
.hp-h{margin:10px 0 0;font-size:var(--text-hero-wide);line-height:var(--text-hero-wide--line-height);letter-spacing:var(--text-hero-wide--letter-spacing);font-weight:var(--text-hero-wide--font-weight);color:var(--fg)}
.hp-h > span{display:block;white-space:nowrap}
.hp-h em{font-style:normal}
.hp-h .azul{color:var(--brand-text)}
.hp-pe{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:end;margin-top:48px;width:0;min-width:100%}
.hp-acts{grid-column:1 / 7;display:flex;flex-wrap:wrap;gap:12px}
/* faixa de stack: mesma medida do slider de segmentos de Softwares (.hx-conf) */
.hp-stack{padding-block:16px var(--section-y-tight)}
.hp-stack .marquee{margin-top:0}
.hp-stack .track{animation-duration:56s}
.hp-stack .tech{font-size:var(--text-h4);white-space:nowrap}
/* subtítulo com a mesma fonte, tamanho e entrelinha do .hx-p de Softwares (17 px, entrelinha 27,2 px); botões alinhados à base dele */
.hp-p{grid-column:8 / 13;margin:0;text-wrap:pretty;font-size:var(--text-body);line-height:var(--text-body--line-height);color:var(--fg-muted)}
/* tablet e celular: foto em cima (versão sem extensão), texto embaixo sobre o preto */
@media (max-width:1100px){
  .hp{height:auto;min-height:0;display:block;padding:calc(min(54svh,460px) - 40px) 0 56px}
  .hp-foto{bottom:auto;height:calc(min(54svh,460px) - 72px)}
  .hp-foto img{object-position:58% 0}
  .hp-veil{bottom:auto;height:calc(min(54svh,460px) - 72px);background:linear-gradient(180deg,rgb(5 5 5 / 0) 0,rgb(5 5 5 / 0) 50%,var(--bg) 96%)}
  .hp-cantos{display:none}
  .hp-bl,.hp-pe{width:auto}
  .hp-h > span{display:inline;white-space:normal}
  .hp-pe{margin-top:32px}
  .hp-acts,.hp-p{grid-column:1 / -1}
  .hp-p{margin-top:24px}
}
@media (max-width:640px){
  .hp-h{font-size:var(--text-h2);line-height:var(--text-h2--line-height)}
  .hp-acts .btn{flex:1 1 100%}
}

/* quem somos: card claro (fundo claro da 2.6, ice-0 → ice-50) com raio de painel, sobre o preto; exceção E49 às regras 1.5 e 2.3 */
.qs{position:relative;isolation:isolate;padding-block:0 var(--section-y-tight)}
/* faixa de pixels em gravata do hero de Softwares (swGravata) atrás do card claro: o centro estreito some atrás do card, as pontas largas aparecem dos lados */
.qs-px{position:absolute;z-index:-1;left:0;top:-80px;display:block;width:100%;height:calc(100% - var(--section-y-tight) + 160px);pointer-events:none}
.qs-card{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:start;padding:clamp(40px,4.4vw,72px) clamp(28px,5vw,88px);border-radius:var(--radius-panel);background:radial-gradient(120% 140% at 0 0,var(--color-ice-0) 40%,var(--color-ice-50) 100%);color:var(--color-ice-900)}
.qs-l{grid-column:1 / 6}
.qs-ml{display:block;font-family:var(--font-mono);font-weight:500;font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--color-ice-900)}
.qs-h{margin:20px 0 0;font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing);font-weight:400;color:var(--color-ice-900)}
.qs-h em{font-style:italic;font-weight:600}
.qs-r{grid-column:7 / 13;display:flex;flex-direction:column;align-items:flex-start;gap:16px}
.qs-r p{margin:0;font-size:var(--text-body);line-height:var(--text-body--line-height);color:var(--color-ice-500);text-wrap:pretty}
.qs-link{margin-top:12px;display:inline-flex;align-items:center;gap:10px;font-size:var(--text-button);font-weight:500;color:var(--color-ice-900);transition:color var(--dur-fast) var(--ease-out)}
.qs-link .ico{transition:transform var(--dur-fast) var(--ease-out)}
.qs-link:hover{color:var(--color-rumo-700)}
.qs-link:hover .ico{transform:translateX(4px)}
@media (max-width:960px){.qs-l,.qs-r{grid-column:1 / -1}.qs-r{margin-top:28px}}@media (max-width:960px){.qs-l,.qs-r{grid-column:1 / -1}.qs-r{margin-top:32px}}
.big{font-size:var(--text-stat);font-weight:var(--text-stat--font-weight);letter-spacing:var(--text-stat--letter-spacing);line-height:var(--text-stat--line-height);font-variant-numeric:tabular-nums;color:var(--fg)}
.leg{color:var(--fg-muted);font-size:var(--text-small)}
.fonte{font-family:var(--font-mono);font-size:var(--text-mono-micro);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--fg-subtle)}

/* serviços */
/* a seção logo abaixo do card Quem somos começa com o respiro curto */
.qs+.sec{padding-top:var(--section-y-tight)}
/* desafios: lista com fios entre as linhas, número fino à esquerda, desafio em h3, solução em fg-muted, rótulo do serviço em pílula e seta em disco ciano */
.ds .ds-h{max-width:none;margin:0}
/* texto paralelo ao título: 3 linhas com entrelinha aberta para a 1ª linha começar na altura das maiúsculas do título e a última terminar na linha de base dele */
.ds-r{max-width:470px}
.ds-r .lead{line-height:1.82}
/* cada desafio num retângulo de fundo, como os cards de agentes da página de IA (preto profundo e contorno quase apagado) */
.ds-lista{list-style:none;margin:72px 0 0;padding:0;display:flex;flex-direction:column;gap:10px}
.ds-lista li{border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925) 0%,var(--color-ink-950) 100%);box-shadow:inset 0 0 0 1px rgb(255 255 255 / .06)}
/* pilha ao rolar, como os Modelos de contratação da Terceirização: cada card fica preso no topo e o seguinte desliza por cima, deixando à mostra uma faixa de 24px do anterior */
.ds-lista{gap:28px}
.ds-lista li{position:sticky}
.ds-lista li:nth-child(1){top:96px}.ds-lista li:nth-child(2){top:120px}.ds-lista li:nth-child(3){top:144px}.ds-lista li:nth-child(4){top:168px}.ds-lista li:nth-child(5){top:192px}
@media (max-width:960px){.ds-lista{gap:10px}.ds-lista li{position:relative;top:auto!important}}
/* uma linha por desafio, como na referência: número | desafio | solução | serviço e seta. Respiro de 72 px entre os blocos; a distância do número ao desafio continua 108 px */
.ds-it{display:grid;grid-template-columns:36px minmax(0,1fr) minmax(0,1fr) 320px;column-gap:72px;align-items:start;padding:44px 40px;color:inherit;border-radius:inherit}
.ds-n{grid-column:1;white-space:nowrap;font-size:var(--text-h2);line-height:1;font-weight:300;font-variant-numeric:tabular-nums;color:var(--fg-subtle);transition:color var(--dur-fast) var(--ease-out)}
.ds-t{grid-column:2;padding-top:10px;font-size:var(--text-h4);line-height:var(--text-h4--line-height);letter-spacing:var(--text-h4--letter-spacing);font-weight:400;color:var(--fg);text-wrap:pretty;transition:color var(--dur-fast) var(--ease-out)}
.ds-p{grid-column:3;padding-top:6px;font-size:var(--text-body);line-height:var(--text-body--line-height);color:var(--fg-muted);text-wrap:pretty}
.ds-acao{grid-column:4;display:flex;align-items:center;gap:6px;padding-top:4px}
/* pílula do serviço igual ao botão secundário do hero ("Fale com um especialista"): só o contorno branco e o texto no meio, em 52 px */
.ds-tag{flex:1;min-width:0;display:inline-flex;align-items:center;justify-content:center;height:52px;padding:0 20px;border-radius:var(--radius-pill);background:transparent;box-shadow:inset 0 0 0 1px rgba(255,255,255,.16);font-size:var(--text-button);font-weight:500;letter-spacing:-.005em;text-align:center;white-space:nowrap;color:var(--fg);transition:box-shadow var(--dur-fast) var(--ease-out),background-color var(--dur-fast) var(--ease-out)}
.ds-it:hover .ds-tag{box-shadow:inset 0 0 0 1px rgba(255,255,255,.34);background:rgba(255,255,255,.03)}
.ds-seta{flex:none;display:grid;place-items:center;width:52px;height:52px;border-radius:50%;background:var(--brand);color:var(--on-brand)}
.ds-seta .ico{width:18px;height:18px;transition:transform var(--dur-fast) var(--ease-out)}
.ds-it:hover .ds-n,.ds-it:hover .ds-t{color:var(--brand)}
.ds-it:hover .ds-seta .ico{transform:translateX(3px)}
.ds-it:focus-visible{outline:2px solid var(--brand);outline-offset:4px}
@media (max-width:1100px){.ds-it{grid-template-columns:36px minmax(0,1fr) minmax(0,1fr);column-gap:48px}.ds-acao{grid-column:3;margin-top:20px}}
@media (max-width:640px){.ds-it{grid-template-columns:minmax(0,1fr);row-gap:12px}.ds-tag{white-space:normal;height:auto;min-height:52px;padding:8px 16px}.ds-n,.ds-t,.ds-p,.ds-acao{grid-column:1 / -1;padding-top:0}.ds-n{font-size:var(--text-h3)}.ds-acao{margin-top:8px}}
/* diferenciais (referência de 2026-12-11): título à esquerda; quadros contornados no preto com a pílula do tipo no canto e o selo no centro */
.df .df-h{max-width:1040px;margin:0}
.df-quadros{margin-top:56px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--gutter)}
.df-q{position:relative;display:grid;place-items:center;margin:0;min-height:280px;padding:56px 24px 32px;border-radius:var(--radius-lg);background:var(--color-ink-1000);box-shadow:inset 0 0 0 1px var(--border-strong)}
.df-pill{position:absolute;top:16px;left:16px;display:inline-flex;align-items:center;height:24px;padding:0 10px;border-radius:var(--radius-pill);box-shadow:inset 0 0 0 1px var(--border-strong);font-family:var(--font-mono);font-size:var(--text-mono-micro);line-height:var(--text-mono-micro--line-height);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--fg-muted)}
/* borda animada dos quadros dos selos (v0.8.21, E56): a luz ciano da S19 girando pela borda em loop, uma volta a cada 3,6 s, com os três quadros defasados; parada com movimento reduzido */
.df-giro{position:absolute;inset:0;z-index:1;border-radius:inherit;overflow:hidden;pointer-events:none;padding:1px;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.df-giro::before{content:"";position:absolute;left:50%;top:50%;width:160%;aspect-ratio:1;transform:translate(-50%,-50%);background:conic-gradient(from 0deg,transparent 0deg,transparent 200deg,var(--color-rumo-600) 260deg,var(--color-light-near) 320deg,var(--color-light-core) 345deg,transparent 360deg);animation:volta calc(var(--dur-cinematic) * 3) linear infinite}
.df-q:nth-child(2) .df-giro::before{animation-delay:calc(var(--dur-cinematic) * -1)}
.df-q:nth-child(3) .df-giro::before{animation-delay:calc(var(--dur-cinematic) * -2)}
@media (prefers-reduced-motion:reduce){.df-giro::before{animation:none}}
.df-q img,.df-msp{height:168px;width:auto;max-width:100%;object-fit:contain}
.df-grid{margin-top:var(--gutter);display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--gutter)}
.df-card{display:flex;align-items:flex-start;gap:16px;padding:28px;border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgb(255 255 255 / .06)}
.df-card h3{margin:0;font-size:var(--text-h4);line-height:var(--text-h4--line-height);letter-spacing:var(--text-h4--letter-spacing);font-weight:500;color:var(--fg)}
.df-card p{margin:8px 0 0;font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--fg-muted)}
@media (max-width:960px){.df-quadros,.df-grid{grid-template-columns:1fr}.df-q{min-height:220px}.df-q img,.df-msp{height:140px}}
.sv-grid{margin-top:72px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--gutter)}
.sv-card{display:flex;flex-direction:column;gap:20px;padding:32px;border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgb(255 255 255 / .06);transition:box-shadow var(--dur-base) var(--ease-out)}
.sv-card:hover{box-shadow:inset 0 0 0 1px rgb(255 255 255 / .06),0 0 32px -10px rgb(0 172 229 / .45)}
.sv-top{display:flex;align-items:center;gap:16px}
.sv-ico{display:grid;place-items:center;width:40px;height:40px;flex:none;border-radius:var(--radius-md);background:var(--color-ink-900);box-shadow:inset 0 0 0 1px var(--border);color:var(--brand)}
/* fio cinza entre seções, mesmo padrão das páginas de serviço */
.sec+.sec::before,.qs+.sec::before{content:"";position:absolute;left:0;right:0;top:0;height:1px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.08) 20%,rgba(255,255,255,.08) 80%,transparent)}
.sv-ico .ico{width:20px;height:20px}
/* cada serviço com o ícone na sua cor (v0.8.15, E50); só o traço do ícone muda, o resto do card segue no ciano */
.sv-ico--infraestrutura{color:var(--color-neon-green)}
.sv-ico--ciberseguranca{color:var(--dm-amber)}
.sv-ico--software{color:var(--dm-indigo)}
.sv-ico--aplicativos{color:var(--color-neon-violet)}
.sv-ico--ia{color:var(--dm-teal)}
.sv-t{font-size:var(--text-h4);line-height:var(--text-h4--line-height);letter-spacing:var(--text-h4--letter-spacing);font-weight:var(--text-h4--font-weight)}
.sv-card p{color:var(--fg-muted);font-size:15px;line-height:1.6}
.sv-card .link{margin-top:auto}
.sv-card:hover .link .ico{transform:translateX(4px)}

/* tradição */
.td-mosaico{margin-top:56px;display:grid;grid-template-columns:5fr 3fr 4fr;gap:var(--gutter);height:590px}
.td-mosaico figure{margin:0;overflow:hidden;border-radius:var(--radius-lg);background:var(--color-ink-900);min-height:0}
.td-mosaico img{width:100%;height:100%;object-fit:cover;display:block;filter:saturate(.8) contrast(1.04);transition:transform var(--dur-slow) var(--ease-out)}
.td-mosaico figure:hover img{transform:scale(1.03)}
.td-col{display:grid;grid-template-rows:1fr 1fr;gap:var(--gutter);min-height:0}
.td-col-r{grid-template-rows:5fr 3fr}
.td-sub{margin-top:var(--section-y-tight);text-align:center;font-size:var(--text-h3);line-height:var(--text-h3--line-height);letter-spacing:var(--text-h3--letter-spacing);font-weight:var(--text-h3--font-weight)}
/* clientes no mesmo slider da faixa de profissionais do hero (bloco escuro, divisórias, bordas esmaecidas), em loop (M09) */
.td-clientes{padding-block:0;margin-top:40px}
.td-clientes .track{animation-duration:44s}
.td-cli img{height:32px;width:auto;object-fit:contain;filter:brightness(0) invert(1);opacity:.52;transition:opacity var(--dur-fast) var(--ease-out)}
.td-cli:hover img{opacity:1}
.td-prova{margin-top:var(--section-y-tight);display:grid;grid-template-columns:5fr 7fr;gap:var(--gutter)}
.td-num,.td-dep{border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgb(255 255 255 / .06);padding:56px}
.td-num{display:flex;flex-direction:column;justify-content:center;gap:40px}
.td-num p{display:flex;flex-direction:column;gap:12px;margin:0}
.td-num .leg{font-size:var(--text-body);max-width:300px}
.td-num2{padding-top:28px;border-top:1px solid var(--border)}
.td-num2 b{font-size:var(--text-h3);font-weight:500;letter-spacing:var(--text-h3--letter-spacing);color:var(--fg)}
.td-num2 span{color:var(--fg-muted);font-size:var(--text-small)}
.td-dep{display:flex;flex-direction:column;gap:32px}
.td-dep-top{display:flex;justify-content:space-between;align-items:center}
.td-aspas{display:grid;place-items:center;width:52px;height:52px;border-radius:var(--radius-md);background:var(--brand);color:var(--on-brand);box-shadow:var(--shadow-lit)}
.td-aspas .ico{width:22px;height:22px;fill:currentColor;stroke:none}
.td-setas{display:flex;gap:12px}
.td-seta{display:grid;place-items:center;width:40px;height:40px;border:0;border-radius:var(--radius-pill);background:var(--color-ink-800);color:var(--fg);cursor:pointer;transition:background-color var(--dur-fast)}
.td-seta:hover{background:var(--color-ink-700)}
.td-seta:focus-visible{outline:2px solid var(--focus-ring);outline-offset:2px}
.td-slides{display:grid}
.td-slide{grid-area:1 / 1;margin:0;display:flex;flex-direction:column;gap:32px;opacity:0;transition:opacity var(--dur-base) var(--ease-out)}
.td-slide.on{opacity:1}
.td-slide blockquote{margin:0;font-size:var(--text-h4);line-height:1.5;letter-spacing:var(--text-h4--letter-spacing);color:var(--fg)}
.td-slide figcaption{display:flex;align-items:center;gap:14px}
.td-slide figcaption img{width:48px;height:48px;border-radius:50%;object-fit:cover}
.td-slide figcaption > span{display:flex;flex-direction:column;gap:2px}
.td-slide figcaption b{font-weight:500}
.td-slide figcaption > span > span{font-size:var(--text-small);color:var(--fg-subtle)}
.td-est{color:var(--brand-text);letter-spacing:.12em;margin-left:6px}

/* produtos */
.pd-grid{margin-top:72px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--gutter)}
.pd-card{display:flex;flex-direction:column;gap:40px;padding:36px;border-radius:var(--radius-panel);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgb(255 255 255 / .06)}
.pd-largo{grid-column:1 / -1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--gutter);align-items:center}
.pd-largo .pd-txt{padding:0 24px}
.pd-txt{display:flex;flex-direction:column;align-items:flex-start;gap:16px}
.pd-tag{color:var(--brand-text)}
.pd-t{font-size:var(--text-h3);line-height:var(--text-h3--line-height);letter-spacing:var(--text-h3--letter-spacing);font-weight:var(--text-h3--font-weight);max-width:520px}
.pd-txt p{color:var(--fg-muted);font-size:15px;line-height:1.6;max-width:520px}
.pd-txt .btn{margin-top:12px}
.pd-tela{height:320px;padding:10px 10px 0;border-radius:var(--radius-lg) var(--radius-lg) 0 0;background:var(--color-ink-600);overflow:hidden;-webkit-mask-image:linear-gradient(180deg,#000 75%,transparent);mask-image:linear-gradient(180deg,#000 75%,transparent)}
.pd-largo .pd-tela{height:360px}
.pd-ui{height:100%;border-radius:var(--radius-sm) var(--radius-sm) 0 0;background:var(--color-ink-925);padding:18px;display:flex;flex-direction:column;gap:14px}
.pd-bar{display:flex;align-items:center;gap:8px;padding-bottom:12px;border-bottom:1px solid var(--border)}
.pd-bar b{font-size:13px;font-weight:500;margin-right:auto}
.pd-bar i{width:44px;height:8px;border-radius:var(--radius-pill);background:var(--color-ink-750)}
.pd-kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.pd-kpis span{display:flex;flex-direction:column;gap:8px;padding:10px;border-radius:var(--radius-md);background:var(--color-ink-850)}
.pd-kpis em,.pd-lista em,.pd-banco em{font-style:normal;font-size:var(--text-label);color:var(--fg-muted)}
.pd-kpis i{display:block;height:6px;border-radius:var(--radius-pill);background:var(--brand)}
.pd-graf{flex:1;display:flex;align-items:flex-end;gap:10px;padding:10px;border-radius:var(--radius-md);background:var(--color-ink-850)}
.pd-graf i{flex:1;border-radius:var(--radius-xs) var(--radius-xs) 0 0;background:linear-gradient(180deg,var(--color-light-near),var(--color-rumo-700))}
.pd-lista{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.pd-lista li{display:flex;align-items:center;gap:12px;padding:12px;border-radius:var(--radius-md);background:var(--color-ink-850);font-size:13px}
.pd-lista li span{width:72px}
.pd-lista li em{margin-right:auto}
.pd-lista .ico{color:var(--success)}
/* peça clara do SGAE no lugar da tela desenhada (v0.8.22, E57): mesma altura da tela do PriceFleet, cantos radius-lg */
.pd-foto{height:320px;border-radius:var(--radius-lg);overflow:hidden;box-shadow:inset 0 0 0 1px var(--border)}
.pd-foto img{display:block;width:100%;height:100%;object-fit:cover}
/* foto real com o tratamento dark da 7.2: saturação menor, contraste um pouco maior e vinheta suave; enquadrada nos rostos */
.pd-foto--dark{position:relative}
.pd-foto--dark img{object-position:50% 30%;filter:saturate(.72) contrast(1.06) brightness(.94)}
.pd-foto--dark::after{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(120% 95% at 50% 35%,transparent 55%,rgb(0 0 0 / .45))}
/* no card largo, a peça do DataCar aparece inteira, na proporção dela (E58) */
.pd-largo .pd-foto{height:auto;aspect-ratio:1098 / 644}
.pd-banco{display:flex;flex-direction:column;gap:10px;padding:12px;border-radius:var(--radius-md);background:var(--color-ink-850)}
.pd-banco i{display:block;height:6px;border-radius:var(--radius-pill);background:linear-gradient(90deg,var(--brand) 64%,var(--color-ink-700) 64%)}

@media (max-width:1100px){
}
@media (max-width:960px){
  .sv-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .td-mosaico{grid-template-columns:1fr 1fr;height:auto}
  .td-a{grid-column:1 / -1;height:320px}
  .td-col{height:420px}
  .td-prova,.pd-grid,.pd-largo{grid-template-columns:1fr}
  .pd-largo .pd-txt{padding:0}
}
@media (max-width:640px){
  .sv-grid{grid-template-columns:1fr}
  .td-col{height:auto;grid-template-rows:none}
  .td-col figure{height:220px}
  .td-num,.td-dep{padding:32px}
}
</style></head>`);

// ---------------------------------------------------------------- JS próprio: contagem, slider e contorno que segue o cursor
troca('</body></html>', `<script>
(function(){
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // números contam ao entrar na tela
  const fmt = (n, mil) => mil ? Math.round(n).toLocaleString('pt-BR') : String(Math.round(n));
  const conta = el => { const fim = +el.dataset.conta, mil = el.hasAttribute('data-milhar'); if (reduce) { el.textContent = fmt(fim, mil); return; } const t0 = performance.now(), dur = 1200; const f = t => { const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3); el.textContent = fmt(fim * e, mil); if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); };
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.unobserve(e.target); conta(e.target); } }), { threshold: .6 });
  document.querySelectorAll('[data-conta]').forEach(el => { el.textContent = '0'; io.observe(el); });
  // avaliações: setas trocam o slide
  const dep = document.getElementById('depoimentos');
  if (dep) { const sl = [...dep.querySelectorAll('.td-slide')]; let i = 0;
    dep.querySelectorAll('.td-seta').forEach(b => b.addEventListener('click', () => { sl[i].classList.remove('on'); sl[i].hidden = true; i = (i + +b.dataset.dir + sl.length) % sl.length; sl[i].hidden = false; void sl[i].offsetWidth; sl[i].classList.add('on'); })); }
  // Quem somos: faixa de pixels em gravata, a mesma do hero de Softwares e Aplicativos. Pausa fora da tela; com movimento reduzido, um quadro parado
  (function gravata(cv){
    if (!cv) return;
    const c = cv.getContext('2d'), AZ = getComputedStyle(document.documentElement).getPropertyValue('--brand').trim() || 'rgb(0,172,229)';
    const cel = 5; let W = 0, H = 0, S = [], F = [], raf = 0, on = false;
    const meia = x => { const k = Math.abs(x - W / 2) / (W / 2); return H * .03 + H * .47 * Math.pow(k, 1.3); };
    const novo = (borda, x0) => ({ borda, u: (Math.random() < .5 ? -1 : 1) * (borda ? Math.random() : Math.pow(Math.random(), .8)), x: x0 === undefined ? -Math.random() * W * .25 : x0, v: .5 + Math.random() * 1.7, L: 3 + Math.floor(Math.random() * (borda ? 12 : 16)), a: .18 + Math.random() * .82 });
    const peso = (s, x) => { if (!s.borda) return 1; const k = Math.abs(x - W / 2) / (W / 2); return Math.max(0, Math.min(1, (k - .22) / .45)); };
    const medir = () => { const r = cv.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0);
      S = Array.from({ length: Math.round(W / 3) }, () => novo(false, Math.random() * W)).concat(Array.from({ length: Math.round(W / 1.25) }, () => novo(true, Math.random() * W)));
      F = Array.from({ length: Math.round(W * H / 700) }, () => [Math.floor(Math.random() * W / cel) * cel, Math.floor(Math.random() * H / cel) * cel]); };
    const quadro = () => {
      c.clearRect(0, 0, W, H); c.fillStyle = AZ; c.globalAlpha = .07; F.forEach(p => c.fillRect(p[0], p[1], cel - 2, cel - 2));
      for (const s of S) {
        s.x += s.v; if (s.x - s.L * cel > W) Object.assign(s, novo(s.borda));
        for (let k = 0; k < s.L; k++) { const x = Math.floor((s.x - k * cel) / cel) * cel; if (x < 0 || x > W) continue; const al = s.a * (1 - k / s.L) * peso(s, x); if (al < .02) continue; const y = Math.round((H / 2 + s.u * meia(x)) / cel) * cel; c.globalAlpha = al; c.fillRect(x, y, cel - 1, cel - 1); }
      }
      c.globalAlpha = 1;
    };
    const passo = () => { quadro(); if (on) raf = requestAnimationFrame(passo); };
    medir(); quadro();
    addEventListener('resize', () => { medir(); quadro(); });
    if (reduce) return;
    const liga = () => { if (!on) { on = true; raf = requestAnimationFrame(passo); } }, desliga = () => { on = false; cancelAnimationFrame(raf); };
    if (!('IntersectionObserver' in window)) { liga(); return; }
    new IntersectionObserver(es => es.forEach(e => e.isIntersecting ? liga() : desliga())).observe(cv);
  })(document.getElementById('pxQs'));
  // diferenciais: símbolo em vidro 3D (mesma geometria, material e luz da S19 publicada), girando 360° em 40 s
  (function vidroDif(){
    const box = document.querySelector('.df-sim'), cv = document.getElementById('dfGlass'); if (!box || !cv) return;
    const parado = matchMedia('(prefers-reduced-motion: reduce)').matches;
    let iniciado = false;
    async function iniciar(){
      if (iniciado || !matchMedia('(min-width: 961px)').matches) return; iniciado = true;
      let THREE;
      try { THREE = await import('https://cdn.jsdelivr.net/npm/three@0.169.0/build/three.module.min.js'); } catch (e) { return; }
      const W = 1.7, R = 11.3;
      function strokeShape(pts, widthAt){
        const L = [], Rr = [];
        for (let i = 0; i < pts.length; i++){
          const p = pts[i], a = pts[Math.max(i - 1, 0)], b = pts[Math.min(i + 1, pts.length - 1)];
          const tg = new THREE.Vector2().subVectors(b, a).normalize(), n = new THREE.Vector2(-tg.y, tg.x), w = widthAt(i / (pts.length - 1)) / 2;
          L.push(p.clone().addScaledVector(n, w)); Rr.push(p.clone().addScaledVector(n, -w));
        }
        const poly = [...L, ...Rr.reverse()], sh = new THREE.Shape();
        sh.moveTo(poly[0].x, poly[0].y); for (let i = 1; i < poly.length; i++) sh.lineTo(poly[i].x, poly[i].y); sh.closePath(); return sh;
      }
      const ringPts = []; { const a0 = THREE.MathUtils.degToRad(205), a1 = THREE.MathUtils.degToRad(-72), N = 160; for (let i = 0; i <= N; i++){ const a = a0 + (a1 - a0) * (i / N); ringPts.push(new THREE.Vector2(Math.cos(a) * R, Math.sin(a) * R)); } }
      const ringShape = strokeShape(ringPts, t => W * (0.08 + 0.92 * THREE.MathUtils.smoothstep(t, 0, 0.28)));
      const spiralPts = new THREE.SplineCurve([[3.6, -10.2], [0.8, -9.9], [-3.0, -9.0], [-5.3, -6.4], [-5.2, -3.4], [-2.8, -1.0], [0.8, 0.6], [3.4, 2.1]].map(([x, y]) => new THREE.Vector2(x, y))).getPoints(140);
      const spiralShape = strokeShape(spiralPts, () => W);
      const end = spiralPts[spiralPts.length - 1], dir = new THREE.Vector2().subVectors(end, spiralPts[spiralPts.length - 4]).normalize(), nor = new THREE.Vector2(-dir.y, dir.x);
      const arrowShape = new THREE.Shape(); { const bw = 2.6, len = 4.2, b1 = end.clone().addScaledVector(nor, bw), b2 = end.clone().addScaledVector(nor, -bw), tip = end.clone().addScaledVector(dir, len); arrowShape.moveTo(b1.x, b1.y); arrowShape.lineTo(tip.x, tip.y); arrowShape.lineTo(b2.x, b2.y); arrowShape.closePath(); }
      const DEPTH = 3.2, opts = { depth: DEPTH, bevelEnabled: true, bevelThickness: 0.7, bevelSize: 0.45, bevelSegments: 8, curveSegments: 48 };
      const mk = sh => { const g = new THREE.ExtrudeGeometry(sh, opts); g.translate(0, 0, -DEPTH / 2); return g; };
      let renderer;
      try { renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true, alpha: false }); } catch (e) { return; }
      renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.5));
      renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.5;
      const scene = new THREE.Scene(); scene.background = new THREE.Color(0x000000);
      const camera = new THREE.PerspectiveCamera(28, 1, 0.1, 200); camera.position.set(0, 0, 58);
      const env = new THREE.Scene(); env.background = new THREE.Color(0x1c1c1f);
      const caixa = (w, h, x, y, z, k) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(k, k, k), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); env.add(m); };
      caixa(40, 6, 0, 30, 10, 14); caixa(6, 40, -32, 0, 8, 10); caixa(6, 40, 32, 0, 8, 10); caixa(50, 5, 0, -28, 12, 6); caixa(60, 40, 0, 0, -40, 1.6); caixa(30, 10, 0, 22, -20, 9); caixa(10, 30, -26, 0, -18, 7); caixa(10, 30, 26, 0, -18, 7); caixa(3, 30, 18, 0, 28, 20);
      const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(env, 0.02).texture; pm.dispose();
      const glass = new THREE.MeshPhysicalMaterial({ color: 0xffffff, metalness: 0, roughness: 0.02, transmission: 1, thickness: 1.4, ior: 1.45, dispersion: 0.3, attenuationColor: new THREE.Color(0xffffff), attenuationDistance: 40, clearcoat: 1, clearcoatRoughness: 0, envMapIntensity: 2.6, specularIntensity: 1 });
      const logo = new THREE.Group(); [ringShape, spiralShape, arrowShape].forEach(sh => logo.add(new THREE.Mesh(mk(sh), glass)));
      const pivot = new THREE.Group(); pivot.rotation.z = THREE.MathUtils.degToRad(-8); pivot.rotation.x = THREE.MathUtils.degToRad(6); pivot.add(logo); scene.add(pivot);
      const medir = () => { const t = cv.clientHeight || 200; renderer.setSize(t, t, false); camera.aspect = 1; camera.updateProjectionMatrix(); };
      addEventListener('resize', medir); medir();
      const SPEED = (Math.PI * 2) / 40; // uma volta a cada 40 s, bem devagar
      let visivel = true, last = performance.now();
      new IntersectionObserver(e => visivel = e[0].isIntersecting).observe(box);
      renderer.setAnimationLoop(now => {
        const dt = Math.min((now - last) / 1000, 0.05); last = now;
        if (!visivel) return;
        if (!parado) pivot.rotation.y += dt * SPEED;
        renderer.render(scene, camera);
      });
      renderer.render(scene, camera);
      box.classList.add('tem3d');
    }
    new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { o.disconnect(); iniciar(); } }, { rootMargin: '50% 0px' }).observe(box);
  })();
  // contorno aceso sob o cursor
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) document.querySelectorAll('.lz').forEach(el => el.addEventListener('pointermove', e => { const r = el.getBoundingClientRect(); el.style.setProperty('--mx', (e.clientX - r.left) + 'px'); el.style.setProperty('--my', (e.clientY - r.top) + 'px'); }));
})();
</script>
</body></html>`);

// Títulos em degradê e azul (v0.8.17, E52, seção 3.4): texto em heading-gradient e o trecho principal em brand-text; o card claro Quem somos fica em fg sólido
const azul = [
  ['id="svT">Nossos serviços</h2>', 'id="svT">Nossos <span class="ac">serviços</span></h2>'],
  ['Tradição no setor<br><span class="tone">financeiro privado.</span>', 'Tradição no setor<br><span class="ac">financeiro privado.</span>'],
  ['id="pdT">Nossos produtos</h2>', 'id="pdT">Nossos <span class="ac">produtos</span></h2>'],
  ['id="fq">Perguntas frequentes</h2>', 'id="fq">Perguntas <span class="ac">frequentes</span></h2>'],
  ['id="ct">Rumo News.<br><span class="tone">Destaque na mídia.</span>', 'id="ct"><span class="ac">Rumo News.</span><br>Destaque na mídia.'],
  ['<span class="tone">Estamos presentes na continuidade.</span>', '<span class="ac">Estamos presentes na continuidade.</span>'],
];
for (const [de, para] of azul) { if (h.split(de).length !== 2) throw new Error('título não encontrado: ' + de); h = h.replace(de, para); }
// fundo da nova Home em preto puro (v0.8.20, E55): o escopo fica em tokens.css
if (!h.includes('<html lang="pt-BR">')) throw new Error('tag html não achada');
h = h.replace('<html lang="pt-BR">', '<html lang="pt-BR" data-fundo="preto-puro">');
h = h.replace('</head>', '<style>/* títulos em degradê e azul (E52, 3.4) */\n.h2:has(.ac){width:fit-content;max-width:100%;color:transparent;background:var(--heading-gradient);-webkit-background-clip:text;background-clip:text}\n.h2 .ac{color:var(--brand-text);-webkit-text-fill-color:var(--brand-text)}\n</style>\n</head>');

// tudo o que era #050505 escrito à mão (véus, sombras, degradês com transparência) vira preto puro; os var(--color-ink-950) mudam pelo escopo de tokens.css (E55)
h = h.replace(/rgba\(5,5,5,/g, 'rgba(0,0,0,').replace(/rgb\(5 5 5 \//g, 'rgb(0 0 0 /');
// padrão do site (E72): botões, fundo, títulos, top headline e card final iguais em todas as páginas
h = aplicarPadrao(h, 'home');
writeFileSync(join(aqui, 'index.html'), h);
console.log('ok', join(aqui, 'index.html'), h.length);
// --producao: versão para o index.html da raiz (site em /rumo-solucoes-site/): sem <base>, âncoras locais e fotos em assets/home/
if (process.argv.includes('--producao')) {
  let p = h.replace(/<base href="\/">\n?/, '').replaceAll(A + 'img/', 'assets/home/').replaceAll(A + '#', '#');
  if (p.includes('.claude/')) throw new Error('sobrou caminho .claude/ na versão de produção');
  writeFileSync(join(raiz, 'index.html'), p);
  console.log('produção', join(raiz, 'index.html'), p.length);
}
