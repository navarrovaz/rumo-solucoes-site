// SGAE (2026-12-13): gera produtos/sgae/index.html no modelo das páginas de produto (guia 12.4, E73).
// Conteúdo, imagens e ordem da página do SGAE no portfólio de cases do usuário (navarrovaz.github.io/PortifolioRumo/sgae.html).
// Fatos: rumo-cowork/knowledge/rumo.md 6.4 e 12.5 (detalhes, resultados e autorização para citar AMSJA e VESAN confirmados em 2026-12-13).
// Imagens em assets/produtos/sgae/ (do portfólio; nas telas do app, nomes e endereços de moradores desfocados).
// O SGAE não tem site próprio: o segundo botão da hero leva ao comercial.
//   node .claude/fontes-paginas/sgae/gerar.mjs <raiz do repositório>
import { gerarProduto, MAIL, SETA } from '../produto/modelo.mjs';

gerarProduto(process.argv[2] || '.', {
  slug: 'sgae',
  nome: 'SGAE',
  descricao: 'SGAE, o sistema da Rumo para autarquias e concessionárias de saneamento: leitura offline com foto e GPS, faturamento no mesmo dia e agência virtual no WhatsApp.',
  hero: { f: 'hero.webp', w: 758, h: 561, alt: 'Notebook com o site do SGAE, software de gestão administrativa de saneamento, cercado por água' },
  titulo: 'Gestão de água e esgoto digital, <span class="ac">do campo ao boleto.</span>',
  lead: 'De anotações em papel e leituras estimadas para um sistema 100% digital, com registro fotográfico, emissão automática de boletos e integração bancária em tempo real.',
  primario: ['Solicitar demonstração', MAIL + 'Demonstra%C3%A7%C3%A3o%20do%20SGAE'],
  secundario: ['Fale com um especialista', MAIL + 'SGAE'],
  sobre: {
    titulo: 'Desenvolvemos o SGAE do zero para conectar <span class="ac">campo, cobrança e cidadão.</span>',
    textos: [
      'A gestão de água e esgoto sempre dependeu de processos manuais: leituras estimadas, anotações em papel, digitação no escritório e filas de atendimento. O resultado era arrecadação comprometida, inadimplência alta e desconfiança do cidadão.',
      'Criamos uma solução SaaS de ponta a ponta, que liga o app dos leituristas ao painel administrativo web e à infraestrutura bancária, da coleta da leitura à baixa do pagamento.',
    ],
  },
  servicos: {
    titulo: 'As frentes que entregaram <span class="ac">o SGAE.</span>',
    texto: 'Engenharia e produto, do diagnóstico às integrações.',
    itens: [
      ['analise', 'Análise e concepção', 'Mapeamos as dores operacionais de concessionárias e autarquias de saneamento. A partir do diagnóstico, estruturamos os requisitos e projetamos uma arquitetura que liga campo, gestão e cidadão num único fluxo digital.'],
      ['arquitetura', 'Arquitetura e desenvolvimento', 'Construímos o sistema do zero: app mobile para os leituristas que funciona sem internet, painel web administrativo e APIs de integração bancária.'],
      ['integracoes', 'Automação e integrações', 'Ligamos o faturamento direto ao banco, com boletos registrados automaticamente, e levamos o autoatendimento do cidadão para o WhatsApp.'],
    ],
  },
  desafio: {
    titulo: 'O saneamento dependia de <span class="ac">papel e estimativa.</span>',
    texto: 'Um mercado inteiro preso a processos desconectados, com impacto direto na arrecadação e na confiança do cidadão.',
    itens: [
      { f: 'desafio-leitura.webp', w: 758, h: 280, alt: 'Mão anota uma medição numa prancheta', t: 'Leituras imprecisas e sem comprovação', p: 'Medições puladas por portão fechado ou estimadas de forma incorreta geravam subcobrança, reduziam a arrecadação e criavam conflitos com moradores que não reconheciam as contas.' },
      { f: 'desafio-processos.webp', w: 758, h: 280, alt: 'Técnico de campo consulta anotações numa prancheta', t: 'Processos manuais e desconectados', p: 'Anotação em papel no campo, digitação no escritório e boletos gerados dias depois da leitura: um ciclo lento, sujeito a erros e incapaz de acompanhar o volume de uma autarquia municipal.' },
      { f: 'desafio-atendimento.webp', w: 758, h: 280, alt: 'Calculadora sobre uma planilha impressa', t: 'Cidadão sem acesso e sem transparência', p: 'Sem canais digitais, o morador enfrentava filas presenciais ou centrais telefônicas congestionadas para pedir segunda via, consultar débitos ou abrir ordens de serviço.' },
    ],
  },
  solucao: {
    titulo: 'Do hidrômetro ao WhatsApp, <span class="ac">tudo num sistema só.</span>',
    texto: 'Telas reais do SGAE em operação.',
    itens: [
      { f: 'tela-app-leitura.webp', w: 1194, h: 672, solta: true, alt: 'App de leitura do SGAE em celulares: login, rotas do leiturista e lista de hidrômetros', t: 'App de leitura offline', p: 'O leiturista registra a leitura com foto obrigatória do hidrômetro e geolocalização automática, mesmo sem internet. Os dados sincronizam com a nuvem assim que a conexão volta, e cada medição fica rastreável.' },
      { f: 'tela-faturamento.webp', w: 1194, h: 672, alt: 'Painel web do SGAE com os relatórios de boletos, leituras, faturamento, rotas e almoxarifado', t: 'Faturamento no mesmo dia', p: 'Depois da validação do gestor no painel web, o sistema calcula o consumo, aplica as tarifas parametrizadas da concessionária e emite os boletos com registro bancário no mesmo dia da leitura.' },
      { f: 'tela-agencia.webp', w: 1194, h: 672, solta: true, alt: 'Celular com a lista de hidrômetros do SGAE', t: 'Agência virtual no WhatsApp', p: 'O cidadão pede segunda via, consulta débitos e recebe avisos de falta de água ou vazamento pelo WhatsApp. As ordens de serviço vão para o celular dos técnicos, e o morador acompanha o status sem fila nem ligação.' },
    ],
  },
  resultados: {
    titulo: 'Leitura comprovada e <span class="ac">cobrança no mesmo dia.</span>',
    texto: 'O impacto da digitalização de ponta a ponta na operação de saneamento de autarquias como a AMSJA, de São José de Almeida, e a VESAN, de Sete Lagoas.',
    img: { f: 'resultado.webp', w: 358, h: 448, alt: 'Ilustração do SGAE: leiturista com o celular e a cobertura administrativa completa do saneamento' },
    itens: [
      [100, '%', 'Das leituras com foto e GPS comprovados'],
      [1, '', 'Dia para emitir o boleto após a leitura'],
      [10, '+', 'Anos atendendo autarquias municipais'],
    ],
  },
  perguntas: [
    ['Para quem o SGAE foi feito?', 'Para autarquias municipais e concessionárias de saneamento básico.'],
    ['O SGAE controla o almoxarifado?', 'Sim. O sistema tem um módulo de almoxarifado inteligente, com o estoque e a movimentação de materiais.'],
    ['A Rumo desenvolve um sistema assim para a minha empresa?', 'Sim. O SGAE nasceu na fábrica de software da Rumo, que cria plataformas sob medida do zero. <a class="link" href="../../servicos/softwares-e-aplicativos/">Conheça Softwares e Aplicativos ' + SETA + '</a>'],
  ],
});
