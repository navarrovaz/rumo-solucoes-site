// DataCar Navigator (2026-12-13): gera produtos/datacar/index.html no modelo das páginas de produto (guia 12.4, E73).
// Conteúdo, imagens e ordem da página do DataCar no portfólio de cases do usuário (navarrovaz.github.io/PortifolioRumo/datacar.html).
// Fatos: rumo-cowork/knowledge/rumo.md 6.6 e 12.5 (detalhes, API e resultados confirmados em 2026-12-13).
// Regra da base: preço anunciado não é preço negociado; o texto deixa a distinção clara.
// Imagens em assets/produtos/datacar/ (do portfólio; as telas foram associadas ao recurso que cada uma mostra).
//   node .claude/fontes-paginas/datacar/gerar.mjs <raiz do repositório>
import { gerarProduto, MAIL, SETA } from '../produto/modelo.mjs';

gerarProduto(process.argv[2] || '.', {
  slug: 'datacar',
  nome: 'DataCar Navigator',
  descricao: 'DataCar Navigator, a plataforma da Rumo que transforma anúncios de veículos em inteligência de preço: preço médio anunciado por região, comparativo FIPE, giro e depreciação.',
  hero: { f: 'hero.webp', w: 758, h: 561, alt: 'Vendedora segura a chave de um carro no salão de uma concessionária' },
  titulo: 'Inteligência de mercado que transforma <span class="ac">anúncios em preço.</span>',
  lead: 'De pesquisas manuais e planilhas dispersas para dashboards em tempo real, com preço médio, depreciação, giro e comparativo FIPE por modelo, versão e região.',
  primario: ['Solicitar demonstração', MAIL + 'Demonstra%C3%A7%C3%A3o%20do%20DataCar%20Navigator'],
  secundario: ['Conhecer o DataCar', 'https://www.datacarnavigator.com.br'],
  sobre: {
    titulo: 'Desenvolvemos o DataCar do zero para transformar anúncios em <span class="ac">precificação regionalizada.</span>',
    textos: [
      'Locadoras, frotistas, concessionárias e revendas tinham o mesmo problema: definir o preço certo de um veículo exigia horas de pesquisa em portais, consulta manual de tabelas e decisões por percepção, sem dados estruturados.',
      'Criamos uma plataforma web que coleta anúncios de veículos em larga escala, valida os dados por regras de negócio e entrega dashboards com sugestão de preço, tempo de giro, matriz de depreciação e integração via API.',
    ],
  },
  servicos: {
    titulo: 'As frentes que entregaram <span class="ac">o DataCar.</span>',
    texto: 'Engenharia de dados e produto, da coleta à API.',
    itens: [
      ['analise', 'Análise e concepção', 'Mapeamos como as empresas precificam veículos e encontramos os gargalos: pesquisas repetitivas, dados fragmentados e nenhuma visão regional. Com esse diagnóstico, estruturamos a arquitetura de dados e os requisitos do sistema.'],
      ['arquitetura', 'Motor de coleta e validação', 'Construímos do zero a coleta de anúncios em larga escala, com uma validação que descarta dados incoerentes, preços fora da realidade e informações inconsistentes. É o que garante a confiança nos indicadores.'],
      ['integracoes', 'Dashboards e API', 'Criamos dashboards com preço médio, comparativo FIPE, tempo de giro, termômetro de liquidez e matriz de depreciação, e levamos os dados por API aos ERPs, às plataformas de frota e às ferramentas analíticas dos clientes.'],
    ],
  },
  desafio: {
    titulo: 'O preço dos veículos era <span class="ac">decidido no escuro.</span>',
    texto: 'Sem dados estruturados, sem visão regional e com alto custo de pesquisa manual.',
    itens: [
      { f: 'desafio-pesquisa.webp', w: 758, h: 280, alt: 'Pessoa consulta uma planilha no monitor do escritório', t: 'Pesquisa de mercado lenta e repetitiva', p: 'As equipes consultavam portais, tabelas e referências avulsas, um veículo por vez. Um processo demorado, sujeito a erros e impossível de escalar para grandes frotas.' },
      { f: 'desafio-regiao.webp', w: 758, h: 280, alt: 'Carro em miniatura sobre um globo com mapas', t: 'Precificação sem visão regional', p: 'O valor de um mesmo veículo varia por estado, quilometragem e versão. Sem dados regionais, as decisões saíam de médias nacionais pouco representativas da realidade de cada empresa.' },
      { f: 'desafio-revenda.webp', w: 758, h: 280, alt: 'Vendedor entrega a chave de um carro a um casal', t: 'Desvalorização sem previsibilidade', p: 'Frotistas e locadoras precisam projetar o valor residual para planejar a renovação da frota e a margem de venda. Sem uma matriz de depreciação confiável, as projeções ficavam expostas a erros graves.' },
    ],
  },
  solucao: {
    titulo: 'Do anúncio ao preço sugerido, <span class="ac">tudo num painel só.</span>',
    texto: 'Telas reais do DataCar Navigator em operação.',
    itens: [
      { f: 'tela-preco.webp', w: 1194, h: 672, solta: true, alt: 'Painel do DataCar com o preço médio comparado à FIPE e ao 0 km, o termômetro de giro e os valores sugerido, maior e menor anunciados', t: 'Inteligência de preço em tempo real', p: 'O DataCar valida milhares de anúncios por semana e mostra o preço médio anunciado, o comparativo com a Tabela FIPE e o preço público do 0 km, por modelo, versão, ano, quilometragem e estado. Preço anunciado não é preço negociado: é a referência do mercado para a negociação.' },
      { f: 'tela-dispersao.webp', w: 1194, h: 672, solta: true, alt: 'Gráfico de dispersão do DataCar com o preço dos anúncios por quilometragem e o valor projetado do veículo', t: 'Giro e liquidez do veículo', p: 'O termômetro de giro classifica a liquidez do modelo em tempo real. A dispersão cruza preço e quilometragem para mostrar se o veículo está bem posicionado, e o tempo médio de venda indica quando ajustar o preço antes que o ativo perca mais valor.' },
      { f: 'tela-estados.webp', w: 1194, h: 672, solta: true, alt: 'Gráfico do DataCar com o preço médio por estado ao longo dos meses', t: 'Matriz de depreciação', p: 'A matriz simula a desvalorização por marca, modelo, versão e categoria ao longo do tempo e dá base de mercado à projeção do valor residual. Frotistas e locadoras planejam a renovação da frota e a margem de venda com mais precisão.' },
    ],
  },
  resultados: {
    titulo: 'Preço decidido com <span class="ac">dados reais do mercado.</span>',
    texto: 'O impacto de automatizar a inteligência de preço no comercial e no financeiro de locadoras, frotistas e concessionárias.',
    img: { f: 'resultado.webp', w: 358, h: 448, alt: 'Ilustração de carros conectados numa malha de dados' },
    itens: [
      [1, 'M+', 'Anúncios analisados por ciclo de mineração'],
      [100, '%', 'Das decisões de preço baseadas em dados reais'],
      [0, '', 'Horas de pesquisa manual para precificar'],
    ],
  },
  perguntas: [
    ['Para quem o DataCar foi feito?', 'Para locadoras, concessionárias, revendas e gestores de frotas, nas decisões de compra e venda de veículos.'],
    ['Qual a diferença para a Tabela FIPE?', 'A FIPE é uma referência média nacional. O DataCar analisa o comportamento do mercado pelos anúncios, com as características de cada veículo e as particularidades de cada região.'],
    ['O DataCar funciona com o PriceFleet?', 'Sim. O DataCar é a fonte de inteligência de mercado do PriceFleet, a plataforma da Rumo que precifica a locação de frotas. <a class="link" href="../pricefleet/">Conheça o PriceFleet ' + SETA + '</a>'],
    ['A Rumo desenvolve um sistema assim para a minha empresa?', 'Sim. O DataCar nasceu na fábrica de software da Rumo, que cria plataformas sob medida do zero. <a class="link" href="../../servicos/softwares-e-aplicativos/">Conheça Softwares e Aplicativos ' + SETA + '</a>'],
  ],
});
