// PriceFleet (2026-12-13): gera produtos/pricefleet/index.html, a primeira página de produto e a referência do modelo (guia 12.4, E73).
// Conteúdo, imagens e ordem da página do PriceFleet no portfólio de cases do usuário (navarrovaz.github.io/PortifolioRumo/pricefleet.html).
// Fatos: rumo-cowork/knowledge/rumo.md 6.1 e 12.5 (stack, wizard, valor residual, alçadas e resultados confirmados em 2026-12-13).
// Imagens em assets/produtos/pricefleet/ (na tela de solicitações, nomes de clientes e usuários desfocados)
// e assets/produtos/pricefleet-concessionaria.webp (a mesma foto do card da Home).
//   node .claude/fontes-paginas/pricefleet/gerar.mjs <raiz do repositório>
import { gerarProduto, MAIL, SETA } from '../produto/modelo.mjs';

gerarProduto(process.argv[2] || '.', {
  slug: 'pricefleet',
  nome: 'PriceFleet',
  descricao: 'PriceFleet, a plataforma SaaS da Rumo que precifica a locação de frotas com valor residual projetado, simulação de ROI, margem e EBITDA e alçadas de aprovação.',
  hero: { src: '../../assets/produtos/pricefleet-concessionaria.webp', w: 1200, h: 800, alt: 'Gestor consulta o PriceFleet num notebook no salão de uma concessionária' },
  titulo: 'Precificação inteligente que <span class="ac">maximiza a rentabilidade de frotas.</span>',
  lead: 'De planilhas e achismos para simulações financeiras em tempo real, com garantia de margem e segurança nos contratos de locação.',
  primario: ['Solicitar demonstração', MAIL + 'Demonstra%C3%A7%C3%A3o%20do%20PriceFleet'],
  secundario: ['Conhecer o PriceFleet', 'https://pricefleet.com.br'],
  sobre: {
    titulo: 'Desenvolvemos a plataforma do zero para preencher <span class="ac">uma lacuna do mercado de locação.</span>',
    textos: [
      'Precificar uma frota sempre foi complexo. Com bases do mercado automotivo e as variáveis de manutenção, o sistema precisa dar segurança à negociação de cada veículo, de forma rápida e automatizada.',
      'Criamos uma solução SaaS escalável, com uma jornada fluida num wizard passo a passo, que integra de ponta a ponta o comercial, o financeiro e as operações do ciclo do ativo.',
    ],
  },
  servicos: {
    titulo: 'As frentes que estruturaram <span class="ac">a plataforma.</span>',
    texto: 'Engenharia e produto, da concepção às integrações.',
    itens: [
      ['analise', 'Análise e concepção', 'Mapeamos o mercado de locação de frotas e as principais dores operacionais. A partir da modelagem do problema, estruturamos os requisitos de negócio e projetamos uma solução focada em governança de dados e controle de margens.'],
      ['arquitetura', 'Arquitetura e desenvolvimento', 'Construímos o sistema do zero, com arquitetura escalável em React, Node.js e AWS, e um wizard que simplifica cálculos complexos, a integração de seguros e as projeções de depreciação.'],
      ['integracoes', 'Automação e integrações', 'Eliminamos tarefas manuais com integrações nativas às bases de mercado (FIPE e DataCar) e aos sistemas de gestão de frotas (Locavia e BlueFleet), para decidir em tempo real.'],
    ],
  },
  desafio: {
    titulo: 'O gargalo das locadoras estava <span class="ac">na precificação.</span>',
    texto: 'Faltava uma plataforma central e inteligente para gerenciar o ciclo dos ativos da frota.',
    itens: [
      { f: 'desafio-planilhas.webp', w: 758, h: 280, alt: 'Monitor com uma planilha de precificação aberta', t: 'Dependência de planilhas e processos manuais', p: 'A precificação era feita em planilhas dispersas e sujeitas a erros graves, o que dificultava a rastreabilidade e a consistência das propostas comerciais.' },
      { f: 'desafio-decisoes.webp', w: 758, h: 280, alt: 'Gestor consulta um notebook ao lado de um carro', t: 'Decisões baseadas em achismo', p: 'Os preços saíam de tabelas engessadas ou da intuição, sem considerar a depreciação real, o valor residual futuro e os deflatores de desgaste.' },
      { f: 'desafio-areas.webp', w: 758, h: 280, alt: 'Pátio com centenas de carros estacionados', t: 'Áreas da empresa desconectadas', p: 'Sem integração entre comercial, financeiro e operações (compra, manutenção e venda do veículo), as propostas demoravam e os prejuízos passavam despercebidos.' },
    ],
  },
  solucao: {
    titulo: 'Da cotação à aprovação, <span class="ac">tudo num fluxo só.</span>',
    texto: 'Telas reais do PriceFleet em operação.',
    itens: [
      { f: 'tela-solicitacoes.webp', w: 894, h: 455, alt: 'Tela de solicitações de preço do PriceFleet, com a lista de propostas e o formulário de nova solicitação', t: 'Wizard de precificação', p: 'Um fluxo linear em seis etapas guia o usuário: Dados Gerais, Condições do Contrato, Dados do Veículo, Projeção Residual, Precificação e Revisão. Assim, nenhum dado fica de fora e nenhum custo operacional é esquecido.' },
      { f: 'tela-valor-residual.webp', w: 894, h: 455, alt: 'Etapa de projeção residual do PriceFleet, com valores de compra, deflatores e depreciações do veículo', t: 'Projeção de valor residual', p: 'Um motor de cálculo estima a depreciação real do ativo com dados de mercado e deflatores dinâmicos, como a quilometragem contratada, o tipo de utilização e o risco de facelift do modelo.' },
      { f: 'tela-precificacao.webp', w: 894, h: 455, alt: 'Etapa de precificação do PriceFleet, com valores do veículo, prazo, franquia de quilometragem e custos projetados', t: 'Simulação e alçadas', p: 'ROI, margem de contribuição, EBITDA e fluxo de caixa projetado entram no fechamento da proposta. Se a margem fica abaixo do limite da empresa, o sistema dispara alertas e o fluxo de aprovação dos diretores.' },
    ],
  },
  resultados: {
    titulo: 'Mais velocidade, controle e <span class="ac">contratos fechados.</span>',
    texto: 'O impacto de centralizar a inteligência de precificação e automatizar os cálculos, no desempenho comercial e financeiro das locadoras.',
    img: { f: 'chave.webp', w: 358, h: 448, alt: 'Entrega da chave de um carro de locação' },
    itens: [
      [90, '%', 'Redução no tempo de elaboração de propostas'],
      [100, '%', 'De rastreabilidade e governança das margens'],
      [23, '%', 'Aumento na taxa de conversão de contratos'],
    ],
  },
  perguntas: [
    ['Para quem o PriceFleet foi feito?', 'Para locadoras de veículos de médio e grande porte, com frotas acima de 200 veículos.'],
    ['De onde vêm os dados de mercado?', 'Da tabela FIPE e do DataCar Navigator, a plataforma de inteligência de mercado automotivo da Rumo, que analisa os anúncios de veículos por modelo, versão, ano, quilometragem e região.'],
    ['A Rumo desenvolve um sistema assim para a minha empresa?', 'Sim. O PriceFleet nasceu na fábrica de software da Rumo, que cria plataformas sob medida do zero. <a class="link" href="../../servicos/softwares-e-aplicativos/">Conheça Softwares e Aplicativos ' + SETA + '</a>'],
  ],
});
