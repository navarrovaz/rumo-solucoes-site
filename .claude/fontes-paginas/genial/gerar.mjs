// Genial (2026-12-14): gera produtos/genial/index.html no modelo das páginas de produto (guia 12.4, E73).
// Conteúdo, imagens e ordem da página do Genial no portfólio de cases do usuário (navarrovaz.github.io/PortifolioRumo/genial.html).
// Fatos: rumo-cowork/knowledge/rumo.md 3 (2017), 6.2 (Sófi atende o Genial), 6.3 (detalhes) e 12.5 (uso interno diário desde 2017 e resultados).
// Regra da base (seção 16): "pioneiro no Brasil" só com sustentação, por isso fica de fora.
// Resultados (100% do time, 0 erros de fórmula e 24/7) confirmados pelo usuário em 2026-12-14 e registrados em rumo.md 6.3 e 12.5.
// O Genial é ferramenta interna: os botões levam a um sistema sob medida (Softwares e Aplicativos), não a uma demonstração.
// Imagens em assets/produtos/genial/ (do portfólio; nomes de colaboradores desfocados nas telas e no celular da hero;
// as telas foram ligadas ao recurso que cada uma mostra).
//   node .claude/fontes-paginas/genial/gerar.mjs <raiz do repositório>
import { gerarProduto, MAIL, SETA } from '../produto/modelo.mjs';

gerarProduto(process.argv[2] || '.', {
  slug: 'genial',
  nome: 'Genial',
  descricao: 'Genial, o sistema de controle de ponto da Rumo: marcação por app com GPS, QR Code e lista coletiva, banco de horas calculado e fechamento do mês em minutos.',
  hero: { f: 'hero.webp', w: 758, h: 561, alt: 'Colaboradora mostra o app do Genial no celular, com o botão de registrar o ponto, o saldo do dia e o banco de horas' },
  titulo: 'Controle de ponto digital que <span class="ac">fecha o mês em minutos.</span>',
  lead: 'De planilhas Excel e furos de ponto para uma plataforma web e mobile, com marcação geolocalizada, banco de horas calculado e ajustes pelo WhatsApp.',
  primario: ['Quero um sistema assim', MAIL + 'Sistema%20de%20controle%20de%20ponto%20como%20o%20Genial'],
  secundario: ['Fale com um especialista', MAIL + 'Genial'],
  sobre: {
    titulo: 'Criamos o Genial em 2017 para acabar com <span class="ac">o fechamento manual da folha.</span>',
    textos: [
      'Antes do Genial, fechar o mês na Rumo custava dias de trabalho da gestão de RH: lançamentos digitados em planilhas Excel lentas, fórmulas frágeis e correções sem fim antes de a folha seguir para a contabilidade.',
      'Levamos toda essa lógica para um sistema web e mobile. Desde então, o Genial controla a jornada, o banco de horas e a frequência de todo o time da Rumo, no uso de todos os dias.',
    ],
  },
  servicos: {
    titulo: 'As frentes que entregaram <span class="ac">o Genial.</span>',
    texto: 'Engenharia de regras, produto multiplataforma e IA.',
    itens: [
      ['analise', 'Mapeamento das regras', 'Mapeamos as regras de escala, horas extras e banco de horas que viviam nas planilhas e as transformamos num motor de cálculo confiável, na nuvem.'],
      ['arquitetura', 'Web, Android e iOS', 'Criamos o sistema web para gestores e colaboradores e os apps nativos para Android e iOS, com coleta de GPS para quem marca o ponto fora do escritório.'],
      ['integracoes', 'Integração com a Sófi', 'Ligamos o Genial à Sófi, a assistente virtual da Rumo, para que pendências e justificativas de ponto também cheguem pelo WhatsApp.'],
    ],
  },
  desafio: {
    titulo: 'O fechamento do mês <span class="ac">dependia de planilhas.</span>',
    texto: 'Dias de digitação, fórmulas que erravam e nenhum controle de quem trabalhava fora do escritório.',
    itens: [
      { f: 'desafio-planilha.webp', w: 758, h: 280, alt: 'Planilhas impressas com tabelas de números e gráficos de barras', t: 'Dias de trabalho no fechamento', p: 'A gestão de RH passava vários dias digitando e corrigindo lançamentos, e a folha chegava atrasada à contabilidade.' },
      { f: 'desafio-ajustes.webp', w: 758, h: 280, alt: 'Pessoa revisa um relatório com gráficos numa prancheta', t: 'Erros de fórmula e furos de ponto', p: 'Fórmulas manuais erravam o cálculo das horas extras, e cada marcação esquecida virava retrabalho de correção.' },
      { f: 'desafio-remoto.webp', w: 758, h: 280, alt: 'Profissional cansada apoia o rosto na mão diante do computador', t: 'Sem rastro de quem trabalha fora', p: 'Com parte do time em campo ou em home office, o ponto era registrado sem geolocalização e sem trilha de auditoria.' },
    ],
  },
  solucao: {
    titulo: 'Do registro do ponto <span class="ac">ao mês aprovado.</span>',
    texto: 'Telas reais do Genial em operação.',
    itens: [
      { f: 'tela-app.webp', w: 1194, h: 672, solta: true, alt: 'App do Genial no celular com o botão Registrar, as marcações do dia, o saldo do dia e o banco de horas', t: 'Marcação em segundos, de onde o time estiver', p: 'O colaborador marca o ponto pelo app com geolocalização, por QR Code no escritório ou na lista coletiva das equipes de campo. Tudo sincroniza na nuvem em tempo real, e o app mostra o saldo do dia e o banco de horas.' },
      { f: 'tela-fechamento.webp', w: 1194, h: 672, solta: true, alt: 'Sistema web do Genial com as entradas e saídas de cada dia do mês, o total, o saldo e os indicadores', t: 'Fechamento calculado pelo sistema', p: 'O painel do RH apura saldos, horas extras e banco de horas na hora, com a aprovação de atestados e correções no mesmo lugar. O fechamento que levava dias passou a sair em minutos.' },
      { f: 'tela-historico.webp', w: 1194, h: 672, solta: true, alt: 'Histórico do Genial com cada inclusão de horário e as mudanças de situação do mês até a aprovação', t: 'Cada ajuste com data, hora e autor', p: 'Inclusões, exclusões e aprovações ficam registradas do lançamento ao envio para o RH. Quando falta uma marcação, o colaborador recebe o alerta e pede o ajuste pela Sófi, no WhatsApp, e o pedido entra no mesmo fluxo.' },
    ],
  },
  resultados: {
    titulo: 'O fechamento do mês <span class="ac">de dias para minutos.</span>',
    texto: 'Com a jornada toda digital, o RH deixou a digitação de lado e passou a cuidar do que é estratégico, com mobilidade e transparência para o time.',
    img: { f: 'resultado.webp', w: 358, h: 448, alt: 'Equipe sorridente reunida em torno de notebooks' },
    itens: [
      [100, '%', 'Do time da Rumo com a jornada controlada pelo Genial'],
      [0, '', 'Erros de fórmula no cálculo de horas extras e banco de horas'],
      [24, '/7', 'De disponibilidade na nuvem para marcar e consultar o ponto'],
    ],
  },
  perguntas: [
    ['O Genial é vendido para outras empresas?', 'Não. O Genial é uma ferramenta interna da Rumo, em uso diário desde 2017 por todo o time.'],
    ['Funciona para um time que trabalha remoto?', 'Sim. A Rumo trabalha em modelo 100% remoto, e o Genial controla a jornada de cada pessoa de onde ela estiver.'],
    ['O que é a Sófi?', 'É a assistente virtual da Rumo, com foco no WhatsApp. Além do Genial, ela atende outros sistemas da Rumo e de clientes e entende áudios, prints e PDFs antes de passar a conversa para um especialista.'],
    ['A Rumo cria um sistema assim para a minha empresa?', 'Sim. O Genial nasceu na fábrica de software da Rumo, que cria sistemas sob medida do zero, das regras de cálculo aos apps. <a class="link" href="../../servicos/softwares-e-aplicativos/">Conheça Softwares e Aplicativos ' + SETA + '</a>'],
  ],
});
