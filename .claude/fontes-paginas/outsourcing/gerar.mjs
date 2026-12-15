// Outsourcing de TI (2026-12-15): gera produtos/outsourcing/index.html no modelo das páginas de produto (guia 12.4, E73).
// Conteúdo, imagens e ordem da página de Outsourcing no portfólio de cases do usuário (navarrovaz.github.io/PortifolioRumo/outsourcing-ti.html).
// Pedido do usuário em 2026-12-15: uma página no menu Produtos para o Outsourcing, como as dos produtos (rótulo "Serviço Rumo").
// Fatos: rumo-cowork/knowledge/rumo.md 2 (2002), 5.1 (modelo, perfis, prazo de 3 a 10 dias, sem vínculo), 12.1 (pico de 40+ no maior cliente)
// e 16.3 (+70.000 demandas e taxa de erro abaixo de 2%). Cliente não nomeado.
// Imagens em assets/produtos/outsourcing/ (do portfólio; a capa é a foto das lideranças no GPTW).
//   node .claude/fontes-paginas/outsourcing/gerar.mjs <raiz do repositório>
import { gerarProduto, MAIL, SETA } from '../produto/modelo.mjs';

gerarProduto(process.argv[2] || '.', {
  slug: 'outsourcing',
  nome: 'Outsourcing de TI',
  rotulo: 'Serviço Rumo · Outsourcing de TI',
  descricao: 'Outsourcing de TI da Rumo: especialistas seniores e squads ágeis alocados com corresponsabilidade pela operação, para bancos, seguradoras e indústrias desde 2002.',
  hero: { f: 'hero.webp', w: 758, h: 561, alt: 'Lideranças da Rumo recebem o troféu do Great Place to Work diante do logo da Rumo' },
  titulo: 'Operações de missão crítica sustentadas <span class="ac">por squads e especialistas.</span>',
  lead: 'Especialistas seniores e squads ágeis alocados com corresponsabilidade pela operação, substituição rápida e o conhecimento do negócio preservado.',
  primario: ['Montar meu time', MAIL + 'Outsourcing%20de%20TI'],
  secundario: ['Fale com um especialista', MAIL + 'Outsourcing%20de%20TI'],
  sobre: {
    titulo: 'Uma parceira de continuidade tecnológica <span class="ac">nos bastidores de grandes empresas.</span>',
    textos: [
      'O Outsourcing de TI da Rumo aloca profissionais e squads de tecnologia sob o pilar da corresponsabilidade operacional. Em vez de só preencher vagas pontuais, a Rumo divide com o cliente a responsabilidade por sistemas complexos de missão crítica.',
      'Desde 2002, quando fechou o primeiro grande contrato bancário, a Rumo atua nos bastidores de bancos, fintechs, seguradoras e indústrias, com especialistas e squads multidisciplinares e substituição ágil de profissionais para evitar paradas.',
    ],
  },
  servicos: {
    titulo: 'As frentes de uma alocação <span class="ac">que não para.</span>',
    texto: 'Composição do time, gestão da continuidade e preparo para a IA.',
    itens: [
      ['analise', 'Composição e alocação', 'Alocação individual de especialistas, como desenvolvedores, DBAs e arquitetos, ou squads multidisciplinares completos, com SM, PO, devs, QA e DevOps.'],
      ['arquitetura', 'Gestão e continuidade', 'Acompanhamento de performance, feedbacks estruturados e substituição rápida de profissionais, sem burocracia, para a operação não parar.'],
      ['integracoes', 'Inovação com IA', 'Preparamos os profissionais alocados para construir, integrar e operar agentes de inteligência artificial dentro da operação do cliente.'],
    ],
  },
  desafio: {
    titulo: 'Contratar, reter e repor <span class="ac">sem parar a operação.</span>',
    texto: 'Os gargalos de atração e de retenção de conhecimento no mercado de tecnologia.',
    itens: [
      { f: 'desafio-contratacao.webp', w: 758, h: 280, alt: 'Profissional cansada aperta os olhos diante de um quadro de anotações', t: 'Contratação lenta', p: 'Recrutar e validar especialistas seniores no mercado tradicional leva tempo, atrasa projetos e derruba a produtividade das equipes.' },
      { f: 'desafio-turnover.webp', w: 758, h: 280, alt: 'Mãos seguram uma prancheta com documentos durante uma reunião', t: 'Alto turnover e perda de conhecimento', p: 'A rotatividade das equipes técnicas leva embora o conhecimento do negócio, obriga a treinar gente nova o tempo todo e estoura orçamentos.' },
      { f: 'desafio-backup.webp', w: 758, h: 280, alt: 'Pessoa analisa um currículo sobre a mesa', t: 'Cadeiras vazias', p: 'A ausência de um profissional-chave sem backup técnico paralisa entregas e deixa sistemas de missão crítica expostos a falhas.' },
    ],
  },
  solucao: {
    titulo: 'Do processo seletivo <span class="ac">ao time integrado.</span>',
    texto: 'Como a Rumo sustenta a qualidade de cada alocação.',
    itens: [
      { f: 'tela-validacao.webp', w: 1194, h: 672, solta: true, alt: 'Equipe reunida em volta da mesa junta as mãos num gesto de parceria', t: 'Validação técnica', p: 'O processo seletivo tem testes práticos e crivos técnicos conduzidos por arquitetos e tech leads experientes. O especialista chega à operação dominando a stack e pronto para atuar.' },
      { f: 'tela-gestao.webp', w: 1194, h: 672, solta: true, alt: 'Profissionais em reunião com um colega por videochamada', t: 'Corresponsabilidade', p: 'A Rumo acompanha a performance de perto e substitui o profissional rapidamente quando necessário. O sucesso da operação e a produtividade do time são responsabilidade dividida.' },
      { f: 'tela-onboarding.webp', w: 1194, h: 672, solta: true, alt: 'Recrutadora com um currículo na prancheta conversa por vídeo com um candidato', t: 'Transição natural', p: 'Onboarding ágil e integração em qualquer região do país, com trabalho remoto, híbrido ou presencial, conforme o modelo da operação.' },
    ],
  },
  resultados: {
    titulo: 'Times que entregam <span class="ac">com segurança e ritmo.</span>',
    texto: 'O impacto da alocação de squads e especialistas da Rumo na segurança e no ritmo das operações dos clientes.',
    img: { f: 'resultado.webp', w: 358, h: 448, alt: 'Aperto de mãos entre dois profissionais' },
    itens: [
      [70, 'k+', 'Demandas técnicas entregues'],
      [2, '%', 'De taxa de erro máxima nas entregas'],
      [40, '+', 'Profissionais alocados ao mesmo tempo no maior cliente'],
    ],
  },
  perguntas: [
    ['Em quanto tempo o profissional começa?', 'De 3 a 10 dias depois da definição do perfil.'],
    ['E se o profissional não performar?', 'A Rumo faz a substituição sem burocracia e acompanha a performance de perto para a operação não parar.'],
    ['Os profissionais têm vínculo com a minha empresa?', 'Não. Os profissionais não têm vínculo trabalhista com o cliente, e o time pode crescer ou diminuir quando a empresa quiser.'],
    ['Quais perfis a Rumo aloca?', 'Profissionais de análise, gestão, desenvolvimento e infraestrutura, do júnior ao especialista. <a class="link" href="../../servicos/terceirizacao/">Conheça a Terceirização ' + SETA + '</a>'],
  ],
});
