// Telemedicina Veterinária (2026-12-15): gera produtos/telemedicina-veterinaria/index.html no modelo das páginas de produto (guia 12.4, E73).
// Case de app de cliente, redesenhado e evoluído pela Rumo. Orientação de 2026-12-15: a marca do cliente não é citada em
// nenhum lugar do site (texto, endereço, nomes de arquivo, descrições de imagem) e o serviço foi descontinuado, então o texto fica no passado.
// Conteúdo, imagens e ordem da página deste case no portfólio de cases do usuário (navarrovaz.github.io/PortifolioRumo).
// Ficam de fora, por não estarem confirmados: as "três etapas", o gateway em Real e Dólar, o prontuário por pet e as teleinterconsultas.
// Fatos: rumo-cowork/knowledge/rumo.md 2 (2022 e 2024) e 6.5.
// Imagens em assets/produtos/telemedicina-veterinaria/ (do portfólio; marca e nomes de pessoas desfocados). A capa é foto do Freepik
// ("Smiley woman and dog with tablet", trocada a pedido do usuário em 2026-12-15), recortada em 758 × 561.
//   node .claude/fontes-paginas/telemedicina-veterinaria/gerar.mjs <raiz do repositório>
import { gerarProduto, MAIL, SETA } from '../produto/modelo.mjs';

gerarProduto(process.argv[2] || '.', {
  slug: 'telemedicina-veterinaria',
  nome: 'Telemedicina Veterinária',
  rotulo: 'Case Rumo · Telemedicina Veterinária',
  descricao: 'Case de telemedicina veterinária: a Rumo redesenhou um app legado e o levou ao Brasil e aos Estados Unidos, com consulta por vídeo 24h e receitas com assinatura digital.',
  hero: { f: 'hero.webp', w: 758, h: 561, alt: 'Tutora sorri abraçada ao golden retriever diante de um tablet, numa consulta por vídeo' },
  titulo: 'Do app legado à <span class="ac">telemedicina veterinária 24h.</span>',
  lead: 'Reconstruímos a base do app, levamos a consulta por vídeo a dois países e criamos receitas com assinatura digital, sem parar o atendimento.',
  primario: ['Quero um app assim', MAIL + 'App%20de%20telemedicina%20veterin%C3%A1ria'],
  secundario: ['Fale com um especialista', MAIL + 'Telemedicina%20veterin%C3%A1ria'],
  sobre: {
    titulo: 'Redesenhamos um app legado e criamos <span class="ac">uma telemedicina veterinária bilíngue.</span>',
    textos: [
      'O cliente chegou à Rumo com um app de telemedicina veterinária que funcionava, mas era instável: travava nos picos de acesso, tinha a interface desatualizada e não estava pronto para outros mercados. A missão era refazer o sistema sem interromper os clientes ativos e sem perder o histórico de tutores e pets.',
      'Refizemos a base técnica, levamos o app aos Estados Unidos com atendimento em português e inglês e criamos recursos clínicos como a receita com assinatura digital certificada ICP-Brasil e os documentos de viagem para pets, com suporte técnico contínuo.',
    ],
  },
  servicos: {
    titulo: 'As frentes que levaram <span class="ac">o app a dois países.</span>',
    texto: 'Engenharia do app, expansão internacional e recursos clínicos.',
    itens: [
      ['arquitetura', 'Redesenho do app legado', 'Diagnóstico da arquitetura e reengenharia do sistema: nova interface para Android, iOS e web, banco de dados estável e monitoramento da nuvem para manter as videochamadas no ar 24 horas.'],
      ['integracoes', 'Expansão internacional', 'App em português e inglês, com o tutor atendido por um veterinário no idioma que escolheu, e publicação nas lojas do Brasil e dos Estados Unidos.'],
      ['analise', 'Recursos clínicos digitais', 'Receitas com assinatura digital certificada ICP-Brasil, aceitas em farmácias, e documentos de viagem para pets, com suporte técnico contínuo.'],
    ],
  },
  desafio: {
    titulo: 'Um app frágil <span class="ac">para um mercado maior.</span>',
    texto: 'Base instável, nenhuma presença fora do Brasil e nenhum jeito de emitir documentos clínicos com validade legal.',
    itens: [
      { f: 'desafio-legado.webp', w: 758, h: 280, alt: 'Pessoa segura o celular numa videochamada e acena com a outra mão', t: 'Base legada instável e sem escala', p: 'O app travava nos picos de conexões simultâneas, o banco de dados falhava e a interface estava ultrapassada. Era preciso reconstruir tudo sem parar o atendimento e sem perder os dados.' },
      { f: 'desafio-idioma.webp', w: 758, h: 280, alt: 'Tutora deitada com o cachorro faz uma videochamada pelo celular', t: 'Barreiras de idioma e de mercado', p: 'Para chegar aos Estados Unidos, o app precisava atender em inglês, deixar o tutor escolher o idioma antes da consulta e cumprir as regras das lojas dos dois países.' },
      { f: 'desafio-receita.webp', w: 758, h: 280, alt: 'Mão de uma pessoa segura a pata de um cachorro', t: 'Receitas sem validade jurídica', p: 'Sem assinatura digital certificada, a receita emitida na consulta por vídeo não valia na farmácia, e o veterinário não podia prescrever medicamentos.' },
    ],
  },
  solucao: {
    titulo: 'Da videochamada <span class="ac">à receita na farmácia.</span>',
    texto: 'Telas do app que a Rumo redesenhou.',
    itens: [
      { f: 'tela-videochamada.webp', w: 1194, h: 672, solta: true, alt: 'Telas do app de telemedicina veterinária com a lista de atendimentos, a ficha do pet e a receita enviada pelo veterinário', t: 'Videochamada 24h sem agendamento', p: 'O motor de vídeo foi refeito para muitas conexões ao mesmo tempo, com baixa latência mesmo em redes móveis. O tutor tocava em iniciar atendimento, escolhia o idioma e falava na hora com um veterinário de plantão, de dia ou de noite.' },
      { f: 'tela-pagamentos.webp', w: 1194, h: 672, solta: true, alt: 'Telas do app de telemedicina veterinária com a videochamada com o veterinário, o menu do tutor e os cartões cadastrados', t: 'Expansão internacional', p: 'O app foi publicado nas lojas do Brasil e dos Estados Unidos, em português e inglês, e ligava cada tutor a um veterinário que falava o idioma escolhido antes da chamada.' },
      { f: 'tela-receita.webp', w: 1194, h: 672, solta: true, alt: 'Tela inicial do app de telemedicina veterinária com o convite para iniciar uma consulta, os pets do tutor e os últimos atendimentos', t: 'Receitas com validade jurídica', p: 'O módulo de assinatura digital certificada ICP-Brasil deu validade às receitas emitidas na consulta por vídeo, aceitas em farmácias físicas e online. O mesmo app emitia os documentos de viagem para pets.' },
    ],
  },
  resultados: {
    titulo: 'Um app estável, <span class="ac">em dois países.</span>',
    texto: 'Do app legado ao lançamento homologado no Brasil e nos Estados Unidos, com atendimento a qualquer hora do dia.',
    img: { f: 'resultado.webp', w: 358, h: 448, alt: 'Tutora sorri ao lado do cachorro enquanto faz uma videochamada pelo celular' },
    itens: [
      [2, '', 'Países com lançamento homologado: Brasil e Estados Unidos'],
      [24, 'h', 'De consulta por vídeo, sem agendamento'],
      [2, '', 'Idiomas de atendimento: português e inglês'],
    ],
  },
  perguntas: [
    ['Este app é um produto da Rumo?', 'Não. É a plataforma de telemedicina veterinária de um cliente. A Rumo redesenhou o app legado e cuidou da evolução e do suporte técnico.'],
    ['Como era a consulta?', 'Por vídeo, 24 horas e sem agendamento: o tutor escolhia o idioma e era atendido na hora por um veterinário de plantão.'],
    ['A receita valia na farmácia?', 'Valia nas farmácias físicas e online que aceitam receita digital, porque levava a assinatura certificada ICP-Brasil do veterinário.'],
    ['A Rumo moderniza um app assim para a minha empresa?', 'Sim. A fábrica de software da Rumo redesenha apps legados e cria aplicativos do zero, da arquitetura à publicação nas lojas. <a class="link" href="../../servicos/softwares-e-aplicativos/">Conheça Softwares e Aplicativos ' + SETA + '</a>'],
  ],
});
