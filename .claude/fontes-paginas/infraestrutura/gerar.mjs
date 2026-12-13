// Infraestrutura e Cibersegurança (2026-12-11, página reimaginada: esboço de 10 blocos aprovado pelo usuário): gera servicos/infraestrutura/index.html.
// Pedido: vender tudo o que a Rumo faz em infraestrutura e segurança, com monitoramento em tempo real, na identidade das páginas publicadas
// (fotos reais escuras e azuis do Magnific, card branco, ícones coloridos, status em verde) e na blocagem padrão do site.
// Fatos: rumo-cowork/knowledge/rumo.md 1.2, 2, 5.1, 5.3, 5.5, 5.6, 7.3, 10.0 e 13. Fora da página: clientes, cases (Localfrio, Livemed), setores e preços.
// Base visual: a página Softwares e Aplicativos (CSS comum, menu, rodapé, scripts comuns, FAQ) e blocos da Home (card branco, cards de serviço,
// faixa escura com divisórias, selos). Fotos em assets/infraestrutura/ (hero, noc, ciber, redes).
//   node .claude/fontes-paginas/infraestrutura/gerar.mjs <raiz do repositório>
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { aplicarPadrao } from '../padrao/padrao.mjs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const fs_ler = n => readFileSync(join(dirname(fileURLToPath(import.meta.url)), n), 'utf8').replace(/\r\n/g, '\n');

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
const cssLuz = (sw.match(/^\.btn-luz[^\n]*\n/gm) || []).join('') + '@keyframes volta{to{transform:translate(-50%,-50%) rotate(360deg)}}\n';
const cssFaq = trecho('/* ---------- S13 · perguntas frequentes em pílulas', '/* ---------- S11 · CTA final com o formulário');
const cssRodape = trecho('/* ---------- rodapé', '/* ---------- responsivo');
const cssSluice = trecho('/* ---------- Softwares e Aplicativos (2026-11-29)', '/* 01 · hero */')
  .replace(/^\/\* -+ Softwares[^\n]*\n/, '');
const cssCta = trecho('/* 11 · chamada final */', '/* 02 · na prática');
const corpo = trecho('</style></head><body>', '<header class="nav"').replace('</style></head><body>', '');
let menu = trecho('<header class="nav"', '<main id="top">').trimEnd();
let rodape = trecho('<footer>', '</footer>', true);
const jsComum = trecho('<script src="https://cdn.jsdelivr.net/npm/lenis', '/* ---------- hero: a luz de cima');
const jsCores = trecho('/* ---------- Softwares: cores dos tokens', '/* ---------- Softwares: faixa de pixels em gravata');
const jsFaq = trecho('/* ---------- perguntas frequentes ---------- */', '\n})();\n</script>');
const ML = (sw.match(/<svg class="ml-i"[\s\S]*?<\/svg>/) || [''])[0];

// menu e rodapé: Softwares deixa de ser a página atual; Infraestrutura passa a ser
const links = h => h
  .replaceAll('href="./" aria-current="page"', 'href="../softwares-e-aplicativos/"')
  .replaceAll('href="../../#infraestrutura"', 'href="./" aria-current="page"').replaceAll('href="../infraestrutura/"', 'href="./" aria-current="page"')
  .replace(/<a href="(?:\.\.\/\.\.\/#servicos|\.\.\/infraestrutura\/|\.\/)"(?: aria-current="page")?>Infraestrutura e Cibersegurança<\/a>/, '<a href="./" aria-current="page">Infraestrutura e Cibersegurança</a>');
menu = links(menu); rodape = links(rodape);

// ---------------------------------------------------------------- ícones (traço 1,5, padrão .ico)
const I = d => `<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
const SETA = I('<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>');
const ICO = {
  suporte: I('<path d="M3 14v-2a9 9 0 0 1 18 0v2"/><path d="M21 15a2 2 0 0 1-2 2h-1v-5h1a2 2 0 0 1 2 2z"/><path d="M3 15a2 2 0 0 0 2 2h1v-5H5a2 2 0 0 0-2 2z"/><path d="M18 17v1a3 3 0 0 1-3 3h-3"/>'),
  acessos: I('<circle cx="7.5" cy="15.5" r="4.5"/><path d="m10.7 12.3 9.3-9.3"/><path d="m17 6 3 3"/><path d="m14.5 8.5 2 2"/>'),
  nuvem: I('<path d="M17.5 19a4.5 4.5 0 1 0-1.4-8.8A6 6 0 0 0 4.5 12.5 3.5 3.5 0 0 0 6 19z"/>'),
  servidores: I('<rect x="3" y="3" width="18" height="7" rx="2"/><rect x="3" y="14" width="18" height="7" rx="2"/><path d="M7 6.5h.01"/><path d="M7 17.5h.01"/>'),
  redes: I('<path d="M5 12.5a10 10 0 0 1 14 0"/><path d="M8.5 16a5 5 0 0 1 7 0"/><path d="M2 9a14 14 0 0 1 20 0"/><path d="M12 19.5h.01"/>'),
  bancos: I('<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5"/><path d="M3 12a9 3 0 0 0 18 0"/>'),
  monitor: I('<path d="M22 12h-2.5a2 2 0 0 0-1.9 1.5l-2.4 8.3a.3.3 0 0 1-.5 0L9.2 2.2a.3.3 0 0 0-.5 0l-2.3 8.3A2 2 0 0 1 4.5 12H2"/>'),
  alerta: I('<path d="M10.3 21a2 2 0 0 0 3.4 0"/><path d="M3.3 15.3A1 1 0 0 0 4 17h16a1 1 0 0 0 .7-1.7C19.4 14 18 12.5 18 8A6 6 0 0 0 6 8c0 4.5-1.4 6-2.7 7.3"/>'),
  disponivel: I('<path d="m12 14 4-4"/><path d="M3.3 19a10 10 0 1 1 17.4 0"/>'),
  pentest: I('<path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/><circle cx="12" cy="12" r="3"/><path d="m16 16-1.9-1.9"/>'),
  hardening: I('<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>'),
  firewall: I('<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M12 9v6"/><path d="M16 15v6"/><path d="M16 3v6"/><path d="M3 15h18"/><path d="M3 9h18"/><path d="M8 15v6"/><path d="M8 3v6"/>'),
  conformidade: I('<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="m9 15 2 2 4-4"/>'),
  mais: I('<path d="M12 5v14"/><path d="M5 12h14"/>'),
  check: I('<path d="M20 6 9 17l-5-5"/>'),
};
const ml = t => `<span class="ml rv">${ML}${t}</span>`;
const MAIL = 'mailto:comercial@rumosolucoes.com?subject=';

// ---------------------------------------------------------------- conteúdo (cada fato numa seção só)
// infraestrutura (5.3, 5.1 perfis e stack): cada serviço com a sua cor, como os serviços da Home
const servicos = [
  ['suporte', 'ciano', 'Suporte técnico', 'Resolução de incidentes e apoio técnico especializado, remoto ou presencial, para a operação não parar.'],
  ['nuvem', 'indigo', 'Nuvem', 'Migração, configuração e administração de ambientes em AWS, Microsoft Azure e Google Cloud.'],
  ['servidores', 'verde', 'Servidores', 'Atualização, manutenção e administração dos servidores que sustentam os seus sistemas.'],
  ['redes', 'teal', 'Redes e conectividade', 'Gerenciamento de redes para uma conexão rápida, estável e segura entre pessoas, sistemas e unidades.'],
  ['bancos', 'violeta', 'Bancos de dados', 'Sustentação de bancos como SQL Server, Oracle, PostgreSQL e MySQL, com administradores dedicados.'],
  ['acessos', 'rosa', 'Acessos e segurança da informação', 'Permissões definidas para cada pessoa e gestão da segurança da informação em todo o ambiente.'],
];
// monitoramento (5.3 e 7.3)
const monitor = [
  ['monitor', 'Monitoramento preventivo 24/7/365', 'O NOC acompanha o ambiente o tempo todo, com ferramentas de observabilidade.'],
  ['alerta', 'Resposta a incidentes', 'Quando algo sai do normal, um especialista que conhece o seu ambiente entra em ação.'],
  ['disponivel', 'Disponibilidade como meta', 'SLAs rígidos, com foco em disponibilidade ininterrupta dos seus sistemas.'],
];
const statusPn = ['Servidores', 'Rede', 'Firewall', 'Bancos de dados'];
// cibersegurança (5.5 e 13: ISO 27001 é prática, não certificação)
const ciber = [
  ['pentest', 'Auditorias e pentests', 'Testes de invasão e auditorias de segurança mostram onde o ambiente está exposto.'],
  ['hardening', 'Hardening', 'Configurações reforçadas em servidores, redes e sistemas para fechar brechas.'],
  ['firewall', 'Vulnerabilidades e firewalls', 'Correção de vulnerabilidades (CVEs) e implementação de WAFs e firewalls FortiGate.'],
  ['conformidade', 'Conformidade', 'Processos em conformidade com a LGPD e com as práticas da ISO 27001.'],
];
// como funciona (5.6 e 5.3)
const etapas = [
  ['Diagnóstico gratuito', 'Um especialista avalia a sua estrutura e mapeia riscos e gargalos, sem custo.'],
  ['Plano sob medida', 'Você recebe o que precisa ser feito, em que ordem, e escolhe como contratar.'],
  ['Implantação', 'O time executa as correções, migrações e configurações combinadas.'],
  ['Monitoramento contínuo', 'Com o ambiente em dia, o NOC passa a acompanhar tudo em tempo real.'],
];
// faixa de serviços (E69): o que a Rumo vende em infraestrutura e segurança, cada um com o ícone na sua cor (5.3 e 5.5)
const faixa = [
  ['suporte', 'ciano', 'Help desk'], ['acessos', 'rosa', 'Controle de acesso'], ['nuvem', 'indigo', 'Nuvem'],
  ['servidores', 'verde', 'Servidores'], ['redes', 'teal', 'Redes'], ['bancos', 'violeta', 'Bancos de dados'],
  ['monitor', 'verde', 'Monitoramento 24/7'], ['pentest', 'ambar', 'Pentest'], ['hardening', 'ambar', 'Hardening'], ['firewall', 'ambar', 'Firewall'],
];
// manifesto (10.0): acende palavra por palavra com a rolagem
const manifesto = 'Criar um sistema é diferente de garantir que ele funcione com segurança, estabilidade e continuidade.';
const manifestoAc = 'A Rumo cuida do ambiente que mantém o seu negócio no ar.';
// quem cuida do seu ambiente (5.1: perfis de infraestrutura e níveis; 5.3: modelo de atendimento)
const perfis = [
  ['redes', 'teal', 'Administrador de redes', 'Cuida da rede e da conectividade entre pessoas, sistemas e unidades.'],
  ['nuvem', 'indigo', 'Especialista em cloud', 'Migra, configura e administra ambientes em AWS, Azure e Google Cloud.'],
  ['suporte', 'ciano', 'Suporte técnico especializado', 'Resolve incidentes e dá o apoio técnico do dia a dia.'],
  ['bancos', 'violeta', 'Administrador de banco de dados', 'Sustenta os bancos de dados que guardam a sua operação.'],
];
const modelo = ['Por hora ou por projeto', 'Sem vínculo recorrente', 'Remoto ou presencial', 'Direto com quem resolve'];
// perguntas frequentes (5.1, 5.3 e 13), sem repetir o que as seções já dizem
const perguntas = [
  ['O diagnóstico gratuito me obriga a contratar?', 'Não. É uma avaliação prévia, sem custo, feita antes de qualquer contratação formal.'],
  ['Quais níveis de profissional vocês oferecem?', 'Júnior, pleno, sênior e especialista ou líder, conforme a complexidade do seu ambiente.'],
  ['A Rumo tem certificação ISO 27001?', 'Não. A Rumo aplica as práticas e os padrões da ISO 27001 nos projetos e nas operações, sem a certificação da norma.'],
];

const faixaSet = faixa.map(([k, c, t]) => `<span class="tech"><span class="tk-i sv-ico--${c}">${ICO[k]}</span>${t}</span>`).join('');
const palavras = t => t.split(' ').map(w => `<span class="mf-w">${w}</span>`).join(' ');

const main = `<main id="top">

<!-- S02 · Hero com foto inteira (E70) e blocagem da referência (E71): texto e botões embaixo à esquerda (colunas 1 a 7)
     e, embaixo à direita (colunas 9 a 12), um card branco com os ícones dos serviços empilhados e a chamada do diagnóstico gratuito -->
<section class="ih" id="hero" aria-labelledby="hT">
  <img class="ih-img" src="../../assets/infraestrutura/hero.webp" width="2000" height="1125" alt="Dupla de especialistas acompanha os sistemas nos monitores do NOC" fetchpriority="high" decoding="async">
  <div class="wrap ih-g">
    <div class="ih-tx">
      ${ml('Infraestrutura e cibersegurança')}
      <h1 class="ih-h rv" id="hT">Sua operação no ar, segura e <span class="ac">monitorada 24 horas por dia.</span></h1>
      <p class="ih-p rv">Suporte, nuvem, servidores, redes, bancos de dados e cibersegurança num só time, com monitoramento em tempo real pelo nosso NOC.</p>
      <div class="ih-acts rv"><a class="btn btn-primary btn-luz" href="${MAIL}Infraestrutura%20e%20ciberseguran%C3%A7a">Fale com um especialista ${SETA}</a><a class="btn btn-secondary" href="#servicos">Ver serviços</a></div>
    </div>
    <a class="ih-card rv" href="${MAIL}Diagn%C3%B3stico%20de%20infraestrutura">
      <span class="ih-av" aria-hidden="true"><span class="sv-ico sv-ico--ciano">${ICO.suporte}</span><span class="sv-ico sv-ico--indigo">${ICO.nuvem}</span><span class="sv-ico sv-ico--ambar">${ICO.firewall}</span><span class="ih-mais">+7</span></span>
      <b>Diagnóstico gratuito da sua infraestrutura.</b>
      <span class="ih-cp">Uma avaliação prévia, sem custo, para entender o seu ambiente e indicar os próximos passos.</span>
    </a>
  </div>
</section>

<!-- S10b · Faixa de serviços (E69): bloco escuro com divisórias, como a faixa da Home; no lugar das tecnologias, os serviços, cada um com o ícone na sua cor -->
<section class="tk" aria-label="Serviços de infraestrutura e cibersegurança">
  <div class="wrap"><div class="marquee tk-m"><div class="track"><div class="set">${faixaSet}</div><div class="set" aria-hidden="true">${faixaSet}</div></div></div></div>
</section>

<!-- S03 · Manifesto (E69): frase de largura total, centrada, que acende palavra por palavra com a rolagem; no lugar do card claro -->
<section class="sec mf" aria-labelledby="mfT">
  <div class="wrap mf-in">
    ${ml('Por que cuidar da base')}
    <h2 class="mf-h" id="mfT">${palavras(manifesto)} <span class="mf-ac">${palavras(manifestoAc)}</span></h2>
  </div>
</section>

<!-- S27 · Serviços em grade: foto alta nas colunas 1 a 4, do título até o fim dos cards (E69); título e parágrafo empilhados à esquerda e seis serviços com ícones coloridos (padrão dos serviços da Home) -->
<section class="sec sv" id="servicos" aria-labelledby="svT">
  <div class="wrap">
    <div class="sv-b">
      <div class="sv-cab">${ml('Infraestrutura')}<h2 class="h2 rv" id="svT">Tudo o que sustenta a sua operação, <span class="ac">num só time.</span></h2><p class="rv">Do suporte do dia a dia à administração de nuvem, servidores, redes e bancos de dados.</p></div>
      <figure class="sv-foto rv"><img src="../../assets/infraestrutura/redes.webp" width="1200" height="798" alt="Switch de rede com cabos de fibra óptica conectados" loading="lazy" decoding="async"><figcaption><span>Nuvem ou on-premise</span>O mesmo cuidado em qualquer ambiente.</figcaption></figure>
      ${servicos.map(([k, c, t, p]) => `<article class="sv-card rv"><span class="sv-top"><span class="sv-ico sv-ico--${c}">${ICO[k]}</span><h3 class="sv-t">${t}</h3></span><p>${p}</p></article>`).join('')}
    </div>
    <p class="sv-pe rv">Precisa de um profissional de infraestrutura dentro do seu time? <a class="link" href="../terceirizacao/">Conheça a Terceirização ${SETA}</a></p>
  </div>
</section>

<!-- S10 · Diferenciais, monitoramento em tempo real: foto larga do NOC com o painel ilustrativo de status (verde) e três pontos embaixo -->
<section class="sec mn" id="monitoramento" aria-labelledby="mnT">
  <div class="wrap">
    <div class="sh"><div class="sh-t">${ml('Monitoramento em tempo real')}<h2 class="h2 rv" id="mnT">O problema é tratado <span class="ac">antes de virar crise.</span></h2></div><p class="sh-p rv">Seu ambiente fica sob o olhar do nosso NOC, com alertas e especialistas prontos para agir.</p></div>
    <div class="mn-foto rv">
      <img src="../../assets/infraestrutura/noc.webp" width="1920" height="1080" alt="Dupla de engenheiros acompanha o ambiente nos monitores de um centro de dados" loading="lazy" decoding="async">
      <div class="mn-pn" aria-hidden="true">
        <div class="mn-cab"><span>Status do ambiente</span><span class="mn-vivo"><i class="pulso"></i>ao vivo</span></div>
        <ul>${statusPn.map(s => `<li><span>${s}</span><b><i></i>Operando</b></li>`).join('')}</ul>
        <svg class="mn-graf" viewBox="0 0 320 56" preserveAspectRatio="none"><polyline id="mnLinha" points=""/></svg>
      </div>
    </div>
    <ul class="mn-l">${monitor.map(([k, t, p]) => `<li class="rv"><span class="mn-ic">${ICO[k]}</span><h3>${t}</h3><p>${p}</p></li>`).join('')}</ul>
  </div>
</section>

<!-- S10 · Diferenciais, cibersegurança: foto à esquerda, texto e quatro frentes com ícones em âmbar (a cor da cibersegurança na Home) à direita -->
<section class="sec cb" id="ciberseguranca" aria-labelledby="cbT">
  <div class="wrap cb-g">
    <figure class="cb-foto rv"><img src="../../assets/infraestrutura/ciber.webp" width="1400" height="933" alt="Especialista em segurança confere uma prancheta entre os servidores" loading="lazy" decoding="async"></figure>
    <div class="cb-tx">
      ${ml('Cibersegurança')}
      <h2 class="h2 rv" id="cbT">Seu ambiente protegido <span class="ac">antes do ataque.</span></h2>
      <p class="cb-p rv">Testamos, corrigimos e reforçamos a infraestrutura para que um ataque encontre a porta fechada.</p>
      <ul class="cb-l">${ciber.map(([k, t, p]) => `<li class="rv"><span class="sv-ico sv-ico--ambar">${ICO[k]}</span><div><h3>${t}</h3><p>${p}</p></div></li>`).join('')}</ul>
    </div>
  </div>
</section>

<!-- S05 · Narrativa, como funciona: números grandes de 01 a 04, ponto numa linha horizontal, título e texto (padrão de Softwares) -->
<section class="sec et-s" id="como-funciona" aria-labelledby="etT">
  <div class="wrap">
    <div class="sh"><div class="sh-t">${ml('Como funciona')}<h2 class="h2 rv" id="etT">Do diagnóstico ao ambiente <span class="ac">monitorado.</span></h2></div><p class="sh-p rv">Quatro passos, sem burocracia, do primeiro contato ao acompanhamento.</p></div>
    <ol class="et">${etapas.map(([t, p], i) => `<li class="et-i rv"><span class="et-n">${String(i + 1).padStart(2, '0')}</span><span class="et-p" aria-hidden="true"></span><h3>${t}</h3><p>${p}</p></li>`).join('')}</ol>
  </div>
</section>

<!-- S24 · Faixa de perfis profissionais (E69): quem cuida do seu ambiente; cabeçalho centrado, quatro perfis de infraestrutura com ícones coloridos
     e, embaixo, o modelo de atendimento em pílulas -->
<section class="sec qc" id="quem-cuida" aria-labelledby="qcT">
  <div class="wrap">
    <div class="qc-cab">${ml('Quem cuida do seu ambiente')}<h2 class="h2 rv" id="qcT">Gente que entende do seu ambiente, <span class="ac">em cada frente.</span></h2><p class="rv">Cada parte da sua infraestrutura fica com o profissional certo, no nível de senioridade que ela pede.</p></div>
    <ul class="qc-g">${perfis.map(([k, c, t, p]) => `<li class="qc-c rv"><span class="sv-ico sv-ico--${c}">${ICO[k]}</span><h3>${t}</h3><p>${p}</p></li>`).join('')}</ul>
    <ul class="qc-m rv">${modelo.map(m => `<li>${ICO.check}${m}</li>`).join('')}</ul>
  </div>
</section>

<!-- S13 · Perguntas frequentes (padrão do site) -->
<section class="sec" id="faq" aria-labelledby="fqT">
  <div class="wrap">
    <div class="cab-e rv"><h2 class="h2" id="fqT">Perguntas <span class="ac">frequentes</span></h2><p>Não achou a sua? Escreva para o time e um especialista responde.</p><a class="link" href="mailto:comercial@rumosolucoes.com">comercial@rumosolucoes.com ${SETA}</a></div>
    <div class="faq rv">${perguntas.map(([q, a], i) => `<div class="qa"><h3><button class="qa-q" type="button" aria-expanded="false" aria-controls="fa${i}">${q}<span class="pm" aria-hidden="true">${ICO.mais}</span></button></h3><div class="qa-a" id="fa${i}" role="region"><div><p>${a}</p></div></div></div>`).join('')}</div>
  </div>
</section>

<!-- S14 · Chamada final: título central, dois botões e a faixa de pixels em degraus embaixo -->
<section class="ct-s" id="contato" aria-labelledby="ctT">
  <div class="wrap ct-in">
    <h2 class="ct-h rv" id="ctT">Comece por um <span class="ac">diagnóstico gratuito.</span></h2>
    <p class="ct-p rv">Um especialista avalia a sua infraestrutura e indica o que precisa de atenção, sem custo e sem compromisso.</p>
    <div class="ct-acts rv"><a class="btn btn-primary btn-luz lg" href="${MAIL}Diagn%C3%B3stico%20de%20infraestrutura">Solicitar diagnóstico gratuito ${SETA}</a><a class="btn btn-secondary lg" href="${MAIL}Conversa%20sobre%20infraestrutura">Falar com um especialista</a></div>
  </div>
  <canvas class="px-deg ct-px" data-s="19" aria-hidden="true"></canvas>
</section>

</main>`;

// ---------------------------------------------------------------- CSS próprio da página (só tokens)
const cssPagina = `
/* ---------- títulos: degradê e azul (E52); em .ac, o trecho principal em brand-text sólido ---------- */
body{margin:0}
h1,h2,.h2,.ih-h,.ct-h{font-weight:500;letter-spacing:-0.04em}
h3{font-weight:500}
.ml{font-family:var(--font-mono);font-weight:500;font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing)}
.h2:has(.ac),.ih-h:has(.ac),.ct-h:has(.ac){width:fit-content;max-width:100%;color:transparent;background:var(--heading-gradient);-webkit-background-clip:text;background-clip:text}
.sh-t .h2 .ac{display:inline}
.pulso{position:relative;display:inline-block;width:8px;height:8px;flex:none;border-radius:50%;background:var(--color-neon-green)}
.pulso::after{content:"";position:absolute;inset:-4px;border-radius:50%;border:1px solid var(--color-neon-green);opacity:0;animation:pulso 2.4s var(--ease-out) infinite}
@keyframes pulso{0%{transform:scale(.5);opacity:.9}100%{transform:scale(1.6);opacity:0}}

/* ---------- 01 · hero com foto inteira (E70): a foto cobre o hero todo, por trás do menu; overlay #050505 da esquerda (até 85%) e da base
   (até o preto do fundo), dentro de 7.2; texto nas colunas 1 a 6, centrado na altura ---------- */
.ih{position:relative;isolation:isolate;overflow:hidden;display:flex;align-items:flex-end;min-height:min(100svh,920px);padding:calc(72px + 48px) 0 clamp(48px,5vw,72px);background:var(--bg)}
.ih-img{position:absolute;z-index:-2;inset:0;width:100%;height:100%;object-fit:cover;object-position:62% center}
.ih::before{content:"";position:absolute;z-index:-1;inset:0;background:linear-gradient(90deg,rgba(5,5,5,.8) 0,rgba(5,5,5,.5) 36%,rgba(5,5,5,.1) 64%,rgba(5,5,5,0) 80%),linear-gradient(0deg,rgba(5,5,5,.9) 0,rgba(5,5,5,.35) 34%,rgba(5,5,5,0) 58%),linear-gradient(180deg,rgba(5,5,5,.55) 0,rgba(5,5,5,0) 18%)}
.ih-g{width:100%;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:end}
.ih-tx{grid-column:1 / 8;display:flex;flex-direction:column;align-items:flex-start}
.ih-h{margin:22px 0 0;font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing);text-wrap:balance}
.ih-p{margin:20px 0 0;max-width:32em;font-size:var(--text-lead);line-height:var(--text-lead--line-height);letter-spacing:var(--text-lead--letter-spacing);color:var(--fg-muted)}
.ih-acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:36px}
.ih-card{grid-column:9 / 13;display:flex;flex-direction:column;align-items:flex-start;gap:12px;padding:24px;border-radius:var(--radius-lg);background:var(--color-ice-0);color:var(--color-ice-900);transition:transform var(--dur-fast) var(--ease-out)}
.ih-card:hover{transform:translateY(-4px)}
.ih-av{display:flex;margin-bottom:8px}
.ih-av>span{margin-left:-10px;border-radius:50%;box-shadow:0 0 0 3px var(--color-ice-0)}
.ih-av>span:first-child{margin-left:0}
.ih-mais{display:grid;place-items:center;width:40px;height:40px;background:var(--brand);color:var(--on-brand);font-size:var(--text-small);font-weight:600}
.ih-card b{font-size:var(--text-h4);line-height:var(--text-h4--line-height);font-weight:500}
.ih-cp{font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--color-ice-500)}

/* ---------- faixa de serviços: bloco escuro com divisórias (padrão da Home), ícone de cada serviço na sua cor (E69) ---------- */
.tk{padding-block:0 var(--section-y-tight)}
.tk-m{border-radius:var(--radius-lg);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08),0 24px 48px -24px rgba(5,5,5,.9);-webkit-mask-image:none;mask-image:none}
.tk-m::before,.tk-m::after{content:"";position:absolute;top:0;bottom:0;width:120px;z-index:1;pointer-events:none}
.tk-m::before{left:0;background:linear-gradient(90deg,var(--color-ink-950),rgba(5,5,5,0));border-radius:var(--radius-lg) 0 0 var(--radius-lg)}
.tk-m::after{right:0;background:linear-gradient(270deg,var(--color-ink-950),rgba(5,5,5,0));border-radius:0 var(--radius-lg) var(--radius-lg) 0}
.tk .track .set{display:flex;align-items:center;gap:0;padding-right:0}
.tk .tech{display:inline-flex;align-items:center;gap:14px;height:88px;padding:0 44px;box-shadow:inset -1px 0 0 rgba(255,255,255,.1);color:var(--fg);font-size:var(--text-h4);font-weight:500;letter-spacing:-.015em;white-space:nowrap;transition:color var(--dur-fast) var(--ease-out)}
.tk-i{display:inline-flex;flex:none}
.tk-i .ico{width:26px;height:26px}

/* ---------- manifesto (S03, E69): frase centrada de largura total; as palavras acendem com a rolagem ---------- */
.mf{padding-top:0}
.mf-in{display:flex;flex-direction:column;align-items:center;gap:28px;text-align:center}
.mf-h{margin:0;max-width:1120px;font-size:var(--text-h1);line-height:var(--text-h1--line-height);letter-spacing:var(--text-h1--letter-spacing);font-weight:500;text-wrap:balance}
.mf-w{color:var(--color-ink-700);transition:color var(--dur-base) var(--ease-out)}
.mf-w.on{color:var(--fg)}
.mf-ac .mf-w.on{color:var(--brand-text)}

/* ---------- infraestrutura: foto alta e seis cards com ícone colorido (padrão dos serviços da Home) ---------- */
.sv-b{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:var(--gutter)}
.sv-cab{grid-column:5 / 13;display:flex;flex-direction:column;align-items:flex-start;gap:20px;padding-bottom:28px}
.sv-cab .h2{margin:0}
.sv-cab p{margin:0;max-width:40em;color:var(--fg-muted)}
.sv-foto{position:relative;grid-column:1 / 5;grid-row:1 / 5;margin:0;min-height:420px;border-radius:var(--radius-lg);overflow:hidden;background:var(--bg-sunken);box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.sv-foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% center}
.sv-foto figcaption{position:absolute;left:0;right:0;bottom:0;display:flex;flex-direction:column;gap:8px;padding:96px 28px 28px;background:linear-gradient(180deg,rgba(5,5,5,0),rgba(5,5,5,.88) 70%);font-size:var(--text-h4);line-height:var(--text-h4--line-height);font-weight:500;color:var(--fg)}
.sv-foto figcaption span{font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);font-weight:500;color:var(--brand-text)}
.sv-card{grid-column:span 4;display:flex;flex-direction:column;gap:16px;padding:28px;border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgba(255,255,255,.06);transition:box-shadow var(--dur-base) var(--ease-out)}
.sv-card:hover{box-shadow:inset 0 0 0 1px rgba(255,255,255,.06),0 0 32px -10px rgba(0,172,229,.45)}
.sv-top{display:flex;align-items:center;gap:16px}
.sv-ico{display:grid;place-items:center;width:40px;height:40px;flex:none;border-radius:var(--radius-md);background:var(--color-ink-900);box-shadow:inset 0 0 0 1px var(--border);color:var(--brand)}
.sv-ico .ico{width:20px;height:20px}
.sv-ico--ciano{color:var(--brand-text)}
.sv-ico--indigo{color:var(--dm-indigo)}
.sv-ico--verde{color:var(--color-neon-green)}
.sv-ico--teal{color:var(--dm-teal)}
.sv-ico--violeta{color:var(--color-neon-violet)}
.sv-ico--rosa{color:var(--dm-rose)}
.sv-ico--ambar{color:var(--dm-amber)}
.sv-t{margin:0;font-size:var(--text-h4);line-height:var(--text-h4--line-height);letter-spacing:var(--text-h4--letter-spacing);font-weight:500}
.sv-card p{margin:0;font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--fg-muted)}
.sv-pe{display:flex;flex-wrap:wrap;align-items:center;gap:12px 20px;margin:40px 0 0;color:var(--fg-muted)}

/* ---------- monitoramento: foto larga do NOC, painel de status e três pontos ---------- */
.mn-foto{position:relative;height:clamp(420px,42vw,600px);border-radius:var(--radius-panel);overflow:hidden;background:var(--bg-sunken);box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.mn-foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 40%}
.mn-foto::after{content:"";position:absolute;inset:0;background:linear-gradient(270deg,rgba(5,5,5,.72) 0,rgba(5,5,5,.2) 45%,rgba(5,5,5,0) 70%);pointer-events:none}
.mn-pn{position:absolute;z-index:1;right:clamp(20px,3vw,40px);bottom:clamp(20px,3vw,40px);width:min(340px,calc(100% - 40px));padding:20px;border-radius:var(--radius-lg);background:rgba(5,5,5,.72);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12),0 24px 48px -16px rgba(5,5,5,.9);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}
.mn-cab{display:flex;justify-content:space-between;align-items:center;padding-bottom:12px;border-bottom:1px solid rgba(255,255,255,.1);font-size:var(--text-small);font-weight:500;color:var(--fg)}
.mn-vivo{display:inline-flex;align-items:center;gap:8px;font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);color:var(--color-neon-green)}
.mn-pn ul{margin:0;padding:6px 0 0;list-style:none}
.mn-pn li{display:flex;justify-content:space-between;align-items:center;padding:9px 0;border-bottom:1px solid rgba(255,255,255,.06);font-size:var(--text-small);color:var(--fg-muted)}
.mn-pn li b{display:inline-flex;align-items:center;gap:8px;font-weight:500;color:var(--color-neon-green)}
.mn-pn li b i{width:6px;height:6px;border-radius:50%;background:var(--color-neon-green)}
.mn-graf{display:block;width:100%;height:56px;margin-top:12px}
.mn-graf polyline{fill:none;stroke:var(--brand);stroke-width:1.5;vector-effect:non-scaling-stroke;stroke-linejoin:round}
.mn-l{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:var(--gutter);margin:48px 0 0;padding:0;list-style:none}
.mn-l li{display:flex;flex-direction:column;align-items:flex-start;gap:12px;padding-top:28px;border-top:1px solid var(--border)}
.mn-ic{display:grid;place-items:center;width:40px;height:40px;border-radius:var(--radius-md);background:var(--color-ink-900);box-shadow:inset 0 0 0 1px var(--border);color:var(--color-neon-green)}
.mn-ic .ico{width:20px;height:20px}
.mn-l h3{margin:4px 0 0;font-size:var(--text-h4);line-height:var(--text-h4--line-height)}
.mn-l p{margin:0;font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--fg-muted)}

/* ---------- cibersegurança: foto à esquerda, texto e lista com divisórias à direita ---------- */
.cb-g{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:var(--gutter);align-items:stretch}
.cb-foto{grid-column:1 / 6;margin:0;min-height:560px;border-radius:var(--radius-lg);overflow:hidden;background:var(--bg-sunken);box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.cb-foto img{display:block;width:100%;height:100%;object-fit:cover;object-position:68% center}
.cb-tx{grid-column:7 / 13;display:flex;flex-direction:column;align-items:flex-start;gap:20px;align-self:center}
.cb-tx .h2{margin:0}
.cb-p{margin:0;max-width:34em;color:var(--fg-muted)}
.cb-l{width:100%;margin:12px 0 0;padding:0;list-style:none;border-bottom:1px solid var(--border)}
.cb-l li{display:flex;align-items:flex-start;gap:20px;padding:22px 0;border-top:1px solid var(--border)}
.cb-l h3{margin:0;font-size:var(--text-h4);line-height:var(--text-h4--line-height)}
.cb-l p{margin:6px 0 0;font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--fg-muted)}

/* ---------- como funciona: números grandes, ponto numa linha horizontal, título e texto ---------- */
.et{position:relative;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));column-gap:var(--gutter);margin:0;padding:0;list-style:none}
.et-i{display:flex;flex-direction:column;align-items:flex-start}
.et-n{font-size:var(--text-h1);line-height:1;letter-spacing:var(--text-h1--letter-spacing);font-weight:500;color:transparent;background:var(--heading-gradient);-webkit-background-clip:text;background-clip:text}
.et-p{position:relative;align-self:stretch;height:1px;margin:28px 0;background:var(--border)}
.et-p::before{content:"";position:absolute;left:0;top:-4px;width:9px;height:9px;border-radius:50%;background:var(--brand);box-shadow:0 0 0 4px var(--bg)}
.et-i h3{margin:0;font-size:var(--text-h4);line-height:var(--text-h4--line-height)}
.et-i p{margin:10px 0 0;font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--fg-muted)}

/* ---------- quem cuida do seu ambiente (S24, E69): cabeçalho centrado, quatro perfis e o modelo de atendimento em pílulas ---------- */
.qc-cab{display:flex;flex-direction:column;align-items:center;gap:20px;margin-bottom:56px;text-align:center}
.qc-cab .h2{margin:0}
.qc-cab p{margin:0;max-width:36em;color:var(--fg-muted)}
.qc-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--gutter);margin:0;padding:0;list-style:none}
.qc-c{display:flex;flex-direction:column;align-items:flex-start;gap:16px;min-height:240px;padding:28px;border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.qc-c h3{margin:auto 0 0;font-size:var(--text-h4);line-height:var(--text-h4--line-height)}
.qc-c p{margin:0;font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--fg-muted)}
.qc-m{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;margin:40px 0 0;padding:0;list-style:none}
.qc-m li{display:inline-flex;align-items:center;gap:10px;padding:10px 18px;border-radius:var(--radius-pill);box-shadow:inset 0 0 0 1px var(--border-strong);font-size:var(--text-small);color:var(--fg)}
.qc-m .ico{width:16px;height:16px;color:var(--color-neon-green)}

/* ---------- chamada final: faixa de pixels em degraus embaixo ---------- */
.ct-p{max-width:620px;font-size:var(--text-lead);line-height:var(--text-lead--line-height);color:var(--fg-muted)}
.ct-h{font-weight:500}
.ct-px{display:block;width:100%;height:clamp(200px,22vw,320px);margin-top:72px}

/* ---------- responsivo ---------- */
@media (max-width:1100px){
  .nav-links{display:none}
  .foot{grid-template-columns:1fr 1fr 1fr}
  .foot .brand{grid-column:1/-1}
  .sv-foto{grid-column:1 / -1;grid-row:auto;min-height:320px}
  .sv-card{grid-column:span 6}
  .et{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:56px}
  .qc-g{grid-template-columns:repeat(2,minmax(0,1fr))}
  .sv-cab{grid-column:1 / -1;order:-1}
}
@media (max-width:960px){
  .sh-t,.sh-p{grid-column:1 / -1}
  .sh-p{margin-top:20px}
  .ih{min-height:100svh;padding-bottom:48px}
  .ih-tx,.ih-card{grid-column:1 / -1}
  .ih-card{margin-top:40px;max-width:420px}
  .ih-img{object-position:68% center}
  .ih::before{background:linear-gradient(0deg,var(--bg) 0,rgba(5,5,5,.88) 42%,rgba(5,5,5,.2) 72%,rgba(5,5,5,.45) 100%)}
  .mn-l{grid-template-columns:1fr;row-gap:32px}
  .cb-foto,.cb-tx{grid-column:1 / -1}
  .cb-foto{min-height:360px;margin-bottom:48px}
}
@media (max-width:640px){
  .nav-right .ai,.nav-right .btn{display:none}
  .menu-btn{display:inline-flex}
  .nav .wrap{gap:16px}
  .ih-p{font-size:var(--text-body);line-height:var(--text-body--line-height)}
  .ih{min-height:0;padding-top:calc(72px + 64vw)}
  .ih-img{height:calc(72px + 96vw);object-position:74% center}
  .ih::before{background:linear-gradient(0deg,var(--bg) 0,var(--bg) calc(100% - 72px - 96vw),rgba(5,5,5,.2) calc(100% - 72px - 40vw),rgba(5,5,5,.45) 100%)}
  .qc-g{grid-template-columns:1fr}
  .cab-e{grid-template-columns:1fr}
  .cab-e .link{grid-column:1;grid-row:auto;white-space:normal}
  .tk .tech{height:68px;padding:0 28px;font-size:var(--text-body)}
  .sv-card{grid-column:1 / -1}
  .mn-foto{height:auto;display:flex;flex-direction:column}
  .mn-foto img{position:relative;height:260px}
  .mn-foto::after{display:none}
  .mn-pn{position:relative;right:auto;bottom:auto;width:auto;margin:12px}
  .et{grid-template-columns:1fr;row-gap:40px}
  .foot{grid-template-columns:1fr 1fr}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important}
  .js .rv{opacity:1;transform:none}
  .mf-w{color:var(--fg)}
  .mf-ac .mf-w{color:var(--brand-text)}
}
`;

const jsPagina = fs_ler('degraus.js') + fs_ler('monitor.js') + fs_ler('manifesto.js');

// ---------------------------------------------------------------- página
const head = `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Infraestrutura e Cibersegurança · Rumo Soluções</title>
<meta name="description" content="Suporte técnico, nuvem, servidores, redes, bancos de dados e cibersegurança num só time, com monitoramento 24/7/365 pelo NOC da Rumo.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@1,600&display=swap">
<link rel="stylesheet" href="../../design-system/tokens.css">
<style>
/* Infraestrutura e Cibersegurança: base da página Softwares e Aplicativos no preto da Rumo, grid de 12 colunas do .wrap (1440px), acento ciano. Valores em design-system/tokens.css · design system v0.8.38 */
`;

const saida = head + cssComum + cssLuz + '\n' + cssFaq + cssRodape + cssSluice + cssCta + cssPagina + '</style></head><body>' + corpo
  + menu + '\n\n' + main + '\n\n' + rodape + '\n\n' + jsComum + jsCores + jsFaq + jsPagina + '\n})();\n</script>\n</body></html>\n';

const destino = join(raiz, 'servicos', 'infraestrutura', 'index.html');
mkdirSync(dirname(destino), { recursive: true });
writeFileSync(destino, aplicarPadrao(saida, 'infra')); // padrão do site (E72)
console.log('ok', destino, saida.length, 'bytes');
