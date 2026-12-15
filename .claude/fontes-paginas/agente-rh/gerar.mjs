// Agente de RH (2026-12-15): gera produtos/agente-rh/index.html no modelo das páginas de produto (guia 12.4, E73).
// Conteúdo e ordem da página do Agente Inteligente de RH no portfólio de cases do usuário (navarrovaz.github.io/PortifolioRumo/agente-inteligente-rh.html).
// Confirmado pelo usuário em 2026-12-15: "mais de 500 currículos por dia". Ficam de fora, por não estarem confirmados:
// 85% de redução, 100% de rastreabilidade e os nomes das ferramentas (n8n, GPT-4, Claude, Evolution API, ClickUp, Google Calendar).
// Fatos: rumo-cowork/knowledge/rumo.md 5.4 (Agente de IA para RH), 9 e 12.5.
// O portfólio não tem imagens: as telas são desenhadas em SVG por telas.mjs (nesta pasta), até haver prints reais.
// A capa é foto do Freepik ("HR staff members analyzing candidates resumes in office", trocada a pedido do usuário em 2026-12-15).
//   node .claude/fontes-paginas/agente-rh/telas.mjs <raiz> && node .claude/fontes-paginas/agente-rh/gerar.mjs <raiz>
import { gerarProduto, MAIL, SETA } from '../produto/modelo.mjs';

gerarProduto(process.argv[2] || '.', {
  slug: 'agente-rh',
  nome: 'Agente de RH',
  rotulo: 'Rumo AI · Agente de RH',
  descricao: 'Agente de RH da Rumo AI: triagem de currículos, qualificação de candidatos pelo WhatsApp e agendamento de entrevistas automáticos, com o RH no controle das decisões.',
  hero: { f: 'hero.webp', w: 758, h: 561, alt: 'Duas profissionais de RH analisam currículos de candidatos no escritório' },
  titulo: 'Do recrutamento manual a <span class="ac">um agente de IA que tria e agenda.</span>',
  lead: 'Triagem de currículos, qualificação pelo WhatsApp e agendamento de entrevistas automáticos, com o RH no controle de cada decisão.',
  primario: ['Quero um agente assim', MAIL + 'Agente%20de%20RH'],
  secundario: ['Fale com um especialista', MAIL + 'Agente%20de%20RH'],
  sobre: {
    titulo: 'Criamos o Agente de RH do zero para <span class="ac">automatizar o funil de seleção.</span>',
    textos: [
      'Vagas de alto volume, como as operacionais e administrativas, recebem centenas de currículos. A triagem manual e a demora no primeiro contato tomam o tempo do RH e fazem a empresa perder bons candidatos.',
      'A Rumo desenhou uma solução sob medida em que a IA trabalha como copiloto: lê os currículos, qualifica os finalistas pelo WhatsApp e propõe os horários de entrevista, enquanto as decisões ficam com o time de RH. O ecossistema é do cliente, sem depender de plataformas de terceiros.',
    ],
  },
  servicos: {
    titulo: 'As frentes que estruturaram <span class="ac">o agente.</span>',
    texto: 'Processo, inteligência artificial e automação da comunicação.',
    itens: [
      ['analise', 'Análise do funil', 'Mapeamos cada fase do recrutamento e os gargalos da operação, e reunimos as candidaturas de todos os canais numa base única.'],
      ['arquitetura', 'Desenvolvimento da IA', 'Criamos o orquestrador dos agentes, com respostas em formato estruturado e regras de proteção nos prompts, para manter a operação segura e evitar respostas inventadas.'],
      ['integracoes', 'Automação da comunicação', 'Automatizamos a conversa com os candidatos pelo WhatsApp e a consulta à agenda do recrutador, para não marcar entrevistas em horários ocupados.'],
    ],
  },
  desafio: {
    titulo: 'O RH soterrado <span class="ac">por currículos.</span>',
    texto: 'Triagem manual, contato lento e agenda desorganizada nas contratações de alto volume.',
    itens: [
      { f: 'desafio-triagem.svg', w: 758, h: 280, alt: 'Pilha de currículos ao lado do contador de mais de 500 currículos recebidos numa vaga', t: 'Sobrecarga de triagem manual', p: 'Vagas operacionais e administrativas recebem mais de 500 currículos num único dia. Ler perfil por perfil consumia o tempo que o RH deveria dedicar ao que é estratégico.' },
      { f: 'desafio-contato.svg', w: 758, h: 280, alt: 'Lista de candidatos pré-aprovados, todos aguardando o primeiro contato', t: 'Lentidão no primeiro contato', p: 'Levava dias para começar a qualificar os candidatos pré-aprovados. Nesse intervalo, o interesse caía e a vaga demorava mais a fechar.' },
      { f: 'desafio-agenda.svg', w: 758, h: 280, alt: 'Agenda da semana com entrevistas sobrepostas e um candidato cadastrado duas vezes', t: 'Desorganização e furos de agenda', p: 'Candidaturas duplicadas em canais diferentes e erros ao propor horários geravam conflitos constantes na agenda do recrutador.' },
    ],
  },
  solucao: {
    titulo: 'Do currículo recebido <span class="ac">à entrevista marcada.</span>',
    texto: 'Telas ilustrativas das três etapas do agente.',
    itens: [
      { f: 'tela-triagem.svg', w: 1194, h: 672, alt: 'Currículo recebido e, ao lado, o card do candidato com o resumo gerado pela IA e o botão para a qualificação', t: 'Triagem e ingestão', p: 'Cada candidatura chega, o currículo é guardado e a IA faz a triagem. Os perfis aderentes ganham um card no pipeline do RH, com um resumo escrito pela IA.' },
      { f: 'tela-whatsapp.svg', w: 1194, h: 672, alt: 'Conversa do agente com um candidato no WhatsApp e o relatório de qualificação ao lado', t: 'Qualificação pelo WhatsApp', p: 'Quando o RH move o card, o agente começa a conversa no WhatsApp com as perguntas essenciais, como pretensão salarial, experiência e disponibilidade, e entrega um relatório estruturado.' },
      { f: 'tela-agenda.svg', w: 1194, h: 672, alt: 'Agenda do recrutador com o horário da entrevista proposto pela IA numa quarta-feira à tarde', t: 'Agendamento inteligente', p: 'Para os aprovados, o agente consulta a agenda do recrutador em tempo real e só propõe horários livres, dentro do horário comercial e fora dos fins de semana.' },
    ],
  },
  resultados: {
    titulo: 'Centenas de currículos <span class="ac">triados no mesmo dia.</span>',
    texto: 'O RH deixa a triagem manual de lado e passa a decidir com os candidatos já qualificados e as entrevistas marcadas.',
    img: { f: 'resultado.svg', w: 358, h: 448, alt: 'Tela do app do RH com o funil da vaga, da triagem pela IA à entrevista marcada, e as últimas atualizações dos candidatos' },
    itens: [
      [500, '+', 'Currículos triados e organizados por dia'],
      [3, '', 'Etapas automatizadas: triagem, qualificação e agendamento'],
    ],
  },
  perguntas: [
    ['O Agente de RH substitui o recrutador?', 'Não. A IA trabalha como copiloto: faz a triagem, a primeira conversa e a proposta de horário, e as decisões continuam com o time de RH.'],
    ['O agente fica com a minha empresa?', 'Sim. O ecossistema é do cliente, sem depender de plataformas de recrutamento de terceiros.'],
    ['Por qual canal o candidato conversa?', 'Pelo WhatsApp. O agente faz as perguntas da qualificação e devolve ao RH um relatório estruturado de cada candidato.'],
    ['A Rumo cria outros agentes de IA?', 'Sim. A Rumo AI cria agentes sob medida para atendimento, vendas e operações. <a class="link" href="../../servicos/inteligencia-artificial/">Conheça Inteligência Artificial ' + SETA + '</a>'],
  ],
});
