# Design System: Site Rumo Soluções

> **Papel:** guia de design vivo do site e dos produtos digitais da Rumo Soluções. Fonte de verdade para qualquer página, seção, componente, landing page ou peça web, consultado por designers, desenvolvedores e agentes do Rumo-cowork.
> **Status:** v0.8.75 de 2026-12-22: revisão do site publicado (E113). O guia passa a descrever o que está no ar em rumosolucoes.com, medido nas 19 páginas: retrato consolidado de botões, tipografia, cores, textura, fotografia e diagramação na nova seção 0.1; botões em `lg` (52 px) e `sm` (40 px), primário com luz no hero e ação em lista com círculo da seta (10.1); título do hero por tipo de página e peso 600 só em detalhes de interface (3.2, 3.3); superfícies claras neutras nas páginas de produto e institucionais, com o texto de apoio em `ink-600` (2.3, 2.4, 8.10); container de 1440 px com margens de 16 a 80 px (4.2, `tokens.css`); raios de 12 px em cards e 24 px em painéis (5.1); fotos em card sem fade, hero com foto de fundo e mosaico (7.2, 7.7); grão a 6% em todas as superfícies (8.1, `tokens.css`); o que destoa do padrão fica nas pendências P14 a P17. Antes, v0.8.74 de 2026-12-18: otimização para buscadores, assistentes de IA e celular (E112). Nenhum texto abaixo de 12px (`mono-micro` passa de 11 para 12px); títulos de 50 a 60 caracteres e descrições de 120 a 160; link canônico, Open Graph e dados estruturados em todas as páginas; imagens em WebP com versões para o celular e texto alternativo; fontes e bibliotecas sem travar o carregamento; `llms.txt`, `llms-full.txt` e `robots.txt` na raiz. Tudo aplicado por `python scripts/otimizar-paginas.py`, que deve rodar depois de gerar qualquer página. Antes, v0.8.73 de 2026-12-18: revisão antes da troca do site no Azure (E111). "Carreiras" leva às vagas na Compleo; as notícias da Home são os artigos do blog; os botões de compartilhar usam o endereço do próprio artigo; nova página 404 no visual do site; o formulário da Terceirização envia para a API do site, como o Contato (P12 resolvida). Antes, v0.8.72 de 2026-12-18: link "Contato" no menu do topo e no menu do celular de todas as páginas, depois de Blog, levando a `/contato/` (10.5, E110). Antes, v0.8.71 de 2026-12-18: página de Contato (`/contato/`) que abre no preto do site e tem, ao lado do rótulo "Contato", o botão "Ver versão clara", que troca para o tom neutro claro das páginas de produto e fica lembrado no navegador; tudo na composição da referência do usuário: título grande à esquerda e texto à direita, formulário num painel cinza-claro com a foto do time ao lado, quatro canais em colunas com ícone em círculo (WhatsApp, e-mail, endereço e redes sociais) e painel final de Trabalhe conosco com fotos verticais da cultura; texto da capa em até 3 linhas e uma linha cinza (`border`) entre as seções; menu claro só na versão clara desta página; o formulário envia para a API do site (`POST /api/contact-submissions`) com os campos dela (10.4, E109). Antes, v0.8.70 de 2026-12-16: balão flutuante do WhatsApp comercial em todas as páginas, a pedido do usuário (Rodapé, E108). Antes, v0.8.69 de 2026-12-16: o rodapé de todas as páginas passa a ter as redes sociais da Rumo (TikTok, Instagram, Facebook e LinkedIn) abaixo dos selos, a pedido do usuário (Rodapé, E107). Antes, v0.8.68 de 2026-12-16: a página do blog (`/blog/`) é refeita na estrutura da referência do usuário (frameworkdigital.com.br/blog): capa em painel com o degradê vivo da capa da Sobre, "BLOG DA RUMO" na margem esquerda do grid e a frase na margem direita, lista de artigos em uma coluna com barra lateral fixa (busca, recentes e temas) e paginação sempre visível; sem card final e com todo azul no azul da marca (`rumo-500`), a pedido do usuário (12.6, E106). Antes, v0.8.67 de 2026-12-16: blog no ar em código: página com a lista de artigos (`/blog/`) e página de artigo com corpo claro de leitura no tom neutro, texto na largura do grid, índice recolhível no topo, fotos e vídeos no meio do texto, tabela, compartilhar no LinkedIn e nos Stories do Instagram, avaliação de 1 a 5 estrelas e comentários com moderação (Supabase); o link "Blog" do menu e do rodapé e o "Ver todas as notícias" da Home passam a levar a `/blog/` (12.6, E105). Antes, v0.8.66 de 2026-12-15: o case de app de cliente passa a se chamar Telemedicina Veterinária, em `/produtos/telemedicina-veterinaria/`, sem citar a marca do cliente em texto, endereço, arquivos e imagens (marca desfocada nas telas e apagada da parede na capa); o texto vai para o passado, porque o serviço foi descontinuado; no menu Produtos, o segmento do item é "Saúde animal" (E104). Antes, v0.8.65 de 2026-12-15: o menu Produtos começa pelo Outsourcing de TI e cada item ganha, ao lado do nome, o segmento atendido em `text-caption` e `fg-subtle` (E103). Antes, v0.8.64 de 2026-12-15: três páginas novas no menu Produtos, no modelo das páginas de produto: Telemedicina Veterinária (case de app de cliente), Agente de RH e Outsourcing de TI, com rótulo próprio na hero; o link "Cases" sai do menu, do rodapé e da página Sobre (E102). Antes, v0.8.63 de 2026-12-15: na página Sobre, os rostos que flutuam na última seção passam a ser os avatares ilustrados da Cultura (E101). Antes, v0.8.62 de 2026-12-15: na página Sobre, o Rumo em Movimento ganha os fatos novos da base (participação voluntária, projeto sem fins lucrativos custeado em mais de 70% pela Rumo, prêmios e kit), o card do meio do GPTW passa a azul e a foto mostra o troféu, e a última seção volta à faixa azul-clara com os botões no padrão da capa (E100). Antes, v0.8.61 de 2026-12-15: na página Sobre, a foto da forma orgânica do Rumo em Movimento passa a ser a do grupo no dia de trilha, enviada pelo usuário (E99). Antes, v0.8.60 de 2026-12-15: na página Sobre, a última seção volta ao card final do padrão do site (E72), com os pixels em movimento, e deixa de ser exceção (E98). Antes, v0.8.59 de 2026-12-15: na página Sobre, os produtos passam a uma grade 2 × 2 com a estrutura de texto dos cards da Home (top headline, título em duas linhas, subtítulo em duas linhas e botão), e o cabeçalho da seção alinha título e texto pela base no grid de 12 colunas (E97). Antes, v0.8.58 de 2026-12-15: na página Sobre, a seção de produtos passa a seguir a blocagem da seção de produtos da Home, nas cores da página, e o botão final vira "Confira nossos cases" no padrão oficial `btn-primary btn-luz lg` (E96). Antes, v0.8.57 de 2026-12-15: na página Sobre, o Rumo em Movimento troca os espaços demarcados por fotos reais: a foto das equipes na forma orgânica e oito fotos na galeria horizontal (E95). Antes, v0.8.56 de 2026-12-15: na página Sobre, as duas fileiras das Ações internas trocam os espaços demarcados por dez fotos reais do time (E94). Antes, v0.8.55 de 2026-12-15: na página Sobre, os rostos dos cards da Cultura viram avatares ilustrados em SVG, o cabeçalho das Ações internas passa a ter o título à esquerda e o texto à direita, lado a lado, e o Rumo em Movimento abre como "o nosso maior case interno", com a assinatura do programa entre aspas abaixo do título (E93). Antes, v0.8.54 de 2026-12-15: na Nossa história da página Sobre, os marcos saem dos cards pastel coloridos para cards neutros (`bg-sunken`, contorno `border`, ícone em `azul-600`), todos do mesmo tamanho e com texto em duas linhas; os textos deixam de citar soluções da Rumo pelo nome (E92). Antes, v0.8.53 de 2026-12-15: a capa da página Sobre passa a ter o texto centralizado, só com rótulo, título, subtítulo e dois botões; o título fica em duas linhas, a primeira maior, e o subtítulo é mais estreito que o título; saem o fio e o card de vidro (E91). Antes, v0.8.52 de 2026-12-15: na página Sobre, sai a seção Onde estamos (mapa), as ações internas passam do preto para o painel azul da capa (`azul-600`, não o ciano da marca) e entram os selos: GPTW Brasil e GPTW Minas Gerais nos cards do GPTW e ISO 9001 no cabeçalho da ISO (E90). Antes, v0.8.51 de 2026-12-15: a página Sobre ganha o visual claro da referência Codify (codify.framer.website) com o conteúdo da E88 intacto: fundo branco e faixas em cinza-gelo, cards pastel em 16 px de raio, uma só faixa escura (ações internas) e um CTA final claro com rostos do time e formas em ciano, exceção ao card final da E72 só nesta página (E89). Antes, v0.8.50 de 2026-12-15: a página Sobre é refeita por inteiro na estrutura de dez blocos do usuário (capa mantida, segmentos em loop, história, mapa, cultura, ações internas, Rumo em Movimento, GPTW, ISO 9001 e produtos), no preto do site com faixas claras neutras; saem os tokens de título `h2-xl`, `h3-xl`, `h3-lg` e `h4-lg`, evolução E88. v0.8.49 de 2026-12-15: na página Sobre, todos os botões voltam ao padrão do site (`btn btn-primary lg` e `btn btn-secondary lg`, com a seta `ico`) e o bloco de título da capa volta ao tamanho das outras páginas (título em `hero-wide`, parágrafo `lead` curto, dois botões); sai o token `capa`, evolução E87. v0.8.48 de 2026-12-15: página Sobre a Rumo ainda mais perto da referência Sterling: capa com o degradê vivo da referência em WebGL (cores `capa-*`, empurrado pelo cursor), títulos e parágrafos com o número de caracteres por linha da referência, trecho azul dos títulos no `rumo-500`, botões azuis, fotos do Magnific nos serviços e setores, história em quatro etapas com fio de progresso e setores que trocam foto e legenda, com os tokens `capa`, `h2-xl`, `h3-xl`, `h3-lg`, `h4-lg`, `radius-xl` e `radius-2xl`, evolução E86. v0.8.47 de 2026-12-14: página Sobre a Rumo com a capa no degradê azul da referência Sterling, painéis e cards azuis no `azul-600` da seção 2 da Política de Qualidade, seções brancas onde a referência é branca e cada texto com o mesmo número de linhas da referência, evolução E85. v0.8.46 de 2026-12-14: página Sobre a Rumo refeita inteira na composição da referência Sterling, página branca com o gelo das faixas claras e painéis pretos arredondados, evolução E84. v0.8.45 de 2026-12-14: página Sobre a Rumo com faixas brancas, cinzas e azuis alternadas com o preto e capa editorial, evolução E83. v0.8.44 de 2026-12-14: página Sobre a Rumo (`/sobre/`) no preto do site, para clientes e talentos, evolução E82. v0.8.43 de 2026-12-14: página do Genial (`/produtos/genial/`) no modelo das páginas de produto, evolução E81. v0.8.42 de 2026-12-14: cores próprias na Política de Qualidade: faixas azuis com texto branco nas seções 2 (`azul-600`, `#0077CC`) e 5 (`azul-700`, `#0066CC`) e faixa da missão no marinho `marinho-950` (`#0A1628`), evolução E78; logos de clientes coloridos em cards que flutuam, evolução E79; fio, bolinhas das top headlines e botão principal da faixa clara em ciano `rumo-500`, e cards dos princípios animados, ainda em E78. Título do hero da página em `text-hero-wide`, maior que os das seções, evolução E80. v0.8.41 de 2026-12-14: página de Política de Qualidade (`/sobre/politica-de-qualidade/`) na composição da página do site antigo, com o tom neutro das faixas claras das páginas de produto e espaços demarcados onde ainda faltam fotos, evolução E77. v0.8.40 de 2026-12-13: ícones coloridos em círculo na seção "Por que a Rumo" da Terceirização, evolução E76, publicada em 2026-12-13. v0.8.39 de 2026-12-13: página do DataCar Navigator (`/produtos/datacar/`) no modelo das páginas de produto, evolução E75, publicada em 2026-12-13. v0.8.38 de 2026-12-13: página do SGAE (`/produtos/sgae/`) no modelo das páginas de produto, com o gerador comum `.claude/fontes-paginas/produto/modelo.mjs`, evolução E74, publicada em 2026-12-13. v0.8.37 de 2026-12-13: primeira página de produto, PriceFleet (`/produtos/pricefleet/`), que vira o modelo padrão das páginas de produto (12.4), com a blocagem, os textos e as imagens da página do produto no portfólio de cases, com faixas brancas e cinza neutras alternadas com o preto (sem o gelo), ciano só no preto e títulos 100% pretos no claro, evolução E73. v0.8.36 de 2026-12-13: padrão do site em todas as páginas (fundo preto puro, títulos em degradê e azul e card final da página de IA, menos na Terceirização, que mantém o formulário; top headline no modelo da página de IA, bolinha azul e texto mono em caixa alta, sem pílula; botões em loop desfeitos a pedido do usuário), evolução E72 (local). v0.8.35 de 2026-12-11: no hero da Infraestrutura, texto e botões embaixo à esquerda e card branco do diagnóstico embaixo à direita, sobre a foto inteira, evolução E71 (local). v0.8.34 de 2026-12-11: na página de Infraestrutura e Cibersegurança, o hero em bento dá lugar a uma foto que ocupa o hero inteiro, enviada pelo usuário, evolução E70 (local). v0.8.33 de 2026-12-11: na página de Infraestrutura e Cibersegurança, hero em bento, faixa de serviços coloridos, manifesto no lugar do card claro e perfis de infraestrutura no lugar de "Por que a Rumo", com diagramações variadas, evolução E69 (local). v0.8.32 de 2026-12-11: a página de Infraestrutura e Cibersegurança é refeita na identidade das páginas publicadas (fotos reais escuras e azuis do Magnific, card branco, ícones coloridos, status em verde) e o painel dos serviços sai do hero, evolução E68 (local). v0.8.31 de 2026-12-11: no hero da página de Infraestrutura e Cibersegurança, a foto do card dá lugar a um painel com os seis serviços (frase digitada com destaques, abas e rodapé), como o card da referência Cartesia, evolução E67 (local). v0.8.30 de 2026-12-11: na página de Infraestrutura e Cibersegurança, o hero com foto de fundo (E65) é recusado e entra o hero na referência Cartesia com a diagramação do Starks: moldura de linhas, texto centrado e a foto num card sobre uma faixa de pixels em degraus em degradê de ciano, evolução E66 (local). v0.8.29 de 2026-12-11: na página de Infraestrutura e Cibersegurança, o hero dos fios (E62) dá lugar ao S02 com foto e fade, na composição do hero com foto de Softwares: a foto de banco de imagem do bloco abaixo do hero (E64) vira o fundo do hero, espelhada, e o bloco sai, exceção a 7.1 e 7.2, evolução E65 (local). v0.8.28 de 2026-12-11: na página de Infraestrutura e Cibersegurança, a faixa de perfis e tecnologias abaixo do hero dá lugar a um retângulo grande com foto, na blocagem do bloco do Starks, exceção a 7.1 e 7.2 (foto de banco de imagem em caixa, sem fade), evolução E64 (local). v0.8.27 de 2026-12-11: a família do site passa a ser a **Inter**, a do site Starks, no lugar da Geist, em títulos, corpo e interface; a Geist Mono fica nos rótulos (3.1), evolução E63 (local). v0.8.26 de 2026-12-11: hero da página de Infraestrutura e Cibersegurança no conceito do site Starks (fios que convergem no símbolo da Rumo), efeito liberado no hero de página interna (S02), evolução E62 (local, em avaliação). v0.8.25 de 2026-12-11: hero da mesma página no conceito do site Signal (mapa de rede vivo com HUD), evolução E61 (recusada pelo usuário e substituída pela E62, não publicada). v0.8.24 de 2026-12-11: a nova Home é aprovada pelo usuário e publicada no lugar da anterior; as evoluções E49 a E58 deixam de ser locais. Entram na biblioteca as sete seções da nova Home (S24 a S30) e o peso 300 nos números da lista de Desafios (3.2), evolução E60. Na mesma entrega, a faixa de perfis profissionais abaixo do hero com os emblemas `dm-*` (2.12) e a faixa de pixels em gravata do hero de Softwares atrás do card "Quem somos", exceções a 2.12 e 9, evolução E59. v0.8.23 de 2026-12-11: card do DataCar na seção de produtos da nova Home com a peça do produto (foto de modelo com o laranja do DataCar e texto na imagem), exceção a 2.1 (laranja), 7.1 e 7.2, evolução E58 (publicada na v0.8.24). v0.8.22 de 2026-12-11: card do SGAE na seção de produtos da nova Home com a peça clara do produto (personagem 3D, celular inclinado com o app), exceção a 1.5, 7.4 e 7.5, evolução E57; na mesma rodada, os produtos da nova Home passam a ser PriceFleet, SGAE e DataCar (publicada na v0.8.24). v0.8.21 de 2026-12-11: quadros dos selos da seção Diferenciais da nova Home com a luz ciano girando pela borda em loop, exceção a 9 (loops perto de texto de leitura), evolução E56; na mesma entrega, a faixa "Empresas que confiam na Rumo" vira o slider da faixa de profissionais do hero, com os logos em cinza (M09) (publicada na v0.8.24). v0.8.20 de 2026-12-11: na nova Home, tudo o que era #050505 vira preto puro (`ink-950` e `bg` passam a `ink-1000` pelo escopo `[data-fundo="preto-puro"]` de `tokens.css`, e os véus e sombras escritos com transparência também), exceção a 1.4, 1.5 e à tabela de neutros; as demais páginas seguem em `ink-950`, evolução E55 (publicada na v0.8.24). v0.8.19 de 2026-12-11: seção Diferenciais da nova Home refeita pela referência do usuário (título à esquerda, três quadros com os selos e três cards), com os quadros dos selos em preto puro, no novo token `ink-1000` (#000000), exceção a 1.4 e 1.5; o símbolo em vidro da E53 sai da seção, evolução E54 (publicada na v0.8.24). v0.8.18 de 2026-12-10: símbolo em vidro 3D da S19 também na seção Diferenciais da nova Home, sozinho e girando devagar, exceção a 2.8, evolução E53 (substituída pela E54, não publicada). v0.8.17 de 2026-12-10: regra de título do site passa a ser degradê e azul (token `heading-gradient` e trecho principal em `brand-text`), no lugar dos dois tons branco e cinza, evolução E52; aplicada na nova Home, as demais páginas aguardam a migração (local). v0.8.16 de 2026-12-10: teste do degradê e azul nos títulos da nova Home, evolução E51 (publicada na v0.8.24). v0.8.15 de 2026-12-10: ícones dos cards de Serviços da nova Home com uma cor por serviço, exceção a 2.9, evolução E50 (publicada na v0.8.24). v0.8.14 de 2026-12-09: card claro "Quem somos" na nova Home, com o título "Sobre a *Rumo*" e a 2ª linha em Geist itálico 600, exceções a 1.5, 2.3 e 3.2, evolução E49 (publicada na v0.8.24). v0.8.13 de 2026-11-30: hero da Home com a 1ª frase do título em azul, a 2ª em branco e os quatro serviços do subtítulo em azul, exceções a 1.4 e 3.4, evolução E48. v0.8.12 de 2026-11-30: Home mais curta, com a S19 logo depois do hero, sem a faixa de tecnologias e sem o manifesto (12.2), evolução E47. v0.8.11 de 2026-11-30: títulos do site (display, h1, hero-wide, h2 e h3) em peso 500 e espaçamento -0,04em, como na página Softwares e Aplicativos (3.2, 3.3), evolução E46. v0.8.10 de 2026-11-29: página Softwares e Aplicativos com slider de segmentos atendidos, 3 cards animados em container dark (Aplicativos, Integração e Sustentação) com wireframes SaaS clean, jornada com desprendimento dos cards em escala 1:1 e tokens `dm-*` (2.12), evolução E45. v0.8.9 de 2026-11-29: hero de Softwares e Aplicativos na blocagem do Sluice, com o título no novo token `hero-wide` (3.3), evolução E44. v0.8.8 de 2026-11-26: retrato real de colaborador no hero da página Softwares e Aplicativos, exceção à 7.2, evolução E43. v0.8.7 de 2026-11-25: no menu de Serviços, "Software" e "Aplicativos Mobile" viram um item só, "Softwares e Aplicativos" (10.5, 12.1), evolução E42. v0.8.6 de 2026-11-24: demonstração da página de IA num card dark, com o WhatsApp Web em tela cheia e o RD Station CRM em sequência (2.10, 2.11, S06), evolução E41. v0.8.5 de 2026-11-24: perguntas frequentes no modelo da página de IA em todas as páginas (S13) e faixa de tecnologias da Home no bloco com divisórias da página de IA (S10b), evolução E40. v0.8.4 aprovada em 2026-11-23 (página de Inteligência Artificial revisada pelo usuário, 12.3): logos de Google Drive, Outlook e DeepSeek na faixa de tecnologias e regra para marcas de cor escura (2.7), interface do WhatsApp nas ilustrações de conversa (2.10) e exceção de loop para o celular do card de destaque (9.5), tudo na evolução E39, usados na página de Inteligência Artificial; o menu passa a apontar para ela. v0.8.3 aprovada em 2026-11-19 (página de Terceirização revisada pelo usuário): primeira página de serviço publicada (12.3), neon verde e violeta nos cards de modelo de contratação (2.9), enxame de cursores que constrói a página e contorno neon que segue o cursor (M19, M20), itens do menu sem página apontando para a Home (evolução E38). v0.8.2 de 2026-11-16: listas de Serviços (Terceirização, Software, Aplicativos Mobile, Inteligência Artificial, Infraestrutura) e Produtos (PriceFleet, DataCar, SGAE, Genial) na navegação, com mapa do site atualizado (10.5, 12.1, evolução E37). v0.8.1 de 2026-11-16: guia alinhado à Home publicada, que é a versão oficial (navegação sem mega menu, rodapé, vidro, S12 Notícias, S17 e numeração da Home; S18 em revisão; evolução E36). v0.8 aprovada em 2026-11-13 (Home em código revisada pelo usuário): serviços na Home com o símbolo da Rumo em vidro 3D como fio condutor (S19, E31), wordmark do arquivo do usuário em Plus Jakarta Sans com degradê prateado (2.8). v0.7 de 2026-11-12: Home reorganizada pela estratégia de posicionamento (S18 Especialistas; S05 e S10 saem da Home; evolução E27), containers no preto com borda neon (E28), logos da stack nas cores originais (E29) e manifesto travado com fundo ciano (E30). v0.6 de 2026-11-09: governança do design system (tokens em `design-system/tokens.css`, verificador automático e registro de pendências, evolução E26). v0.5 aprovada em 2026-10-23 (Home em código revisada pelo usuário): site só no preto infinito, textura de linhas + grão em movimento, spotlight que acompanha o cursor, CTA em todo card de serviço, faixa de tecnologias, avaliações do Google e perguntas frequentes (evoluções E19 a E25). v0.4 aprovada em 2026-10-22. Promovido a guia de contexto em `style/` em 2026-10-23. Evoluções E01 a E25 aplicadas ao manual de design (seção 18 deste documento).
> **Referência em código:** o site publicado em https://rumosolucoes.com (desde 2026-12-18, a partir do `main` deste repositório), com todos os efeitos deste guia funcionando. O retrato do que está no ar fica na seção 0.1.
> **Contexto visual:** este arquivo não tem imagens. Para ver cada padrão, consulte o PDF `Designer Gráfico/output/2026-10-22-design-system-site/Rumo-Solucoes-Design-System-Site-v0.4.pdf` (pasta Rumo-cowork do OneDrive; as saídas não estão no repositório) (42 páginas, sumário na página 2) e o Figma [Rumo · Site · Design System](https://www.figma.com/design/5t3Mwrd1SHHL1t9K7SGZKS) (time Marketing Rumo).
> **Escopo:** site institucional rumosolucoes.com (marca mãe Rumo Soluções, com páginas de produto) e produtos digitais.
> **Base:** `rumo-cowork/Designer Gráfico/style/manual-de-design.md` (identidade atual), evoluída para web. O resumo das regras do site está no manual, seção 18.
> **Plataforma alvo:** Next.js (App Router) + Tailwind CSS v4 · biblioteca espelhada no Figma
> **Contexto institucional:** `rumo-cowork/knowledge/rumo.md`

---

## Índice

0. Como usar este documento (0.1 Padrão do site publicado)
1. Direção criativa
2. Cor
3. Tipografia
4. Layout, grid e espaçamento
5. Forma: raios, bordas e profundidade
6. Iconografia
7. Imagem: fotografia, 3D, IA e mockups
8. Efeitos e texturas
9. Movimento
10. Componentes
11. Biblioteca de seções
12. Arquitetura do site e templates de página
13. Logotipo e selos no site
14. Conteúdo e microcopy
15. Acessibilidade e performance
16. Tokens (CSS + Tailwind v4)
17. Biblioteca no Figma
18. Evoluções propostas para o manual
19. Pendências
20. Checklist de página

---

## 0. Como usar este documento

Este é o documento de contexto para quem projeta ou desenvolve qualquer página, seção ou componente do novo site: designers, desenvolvedores e agentes de IA.

**Hierarquia:**

1. solicitação atual do usuário;
2. este documento, para tudo o que é específico do site;
3. `rumo-cowork/Designer Gráfico/style/manual-de-design.md`, para tudo o que este documento não cobre;
4. `rumo-cowork/knowledge/rumo.md`, para fatos, números, serviços e produtos.

**Regras de leitura:**

- Valores de token (`design-system/tokens.css`, seção 16) são a fonte de verdade técnica. Tabelas ao longo do texto explicam o porquê.
- Itens **[EVOLUÇÃO]** marcam onde o site amplia o manual. Todos (E01 a E25) foram aprovados e aplicados ao manual em 2026-10-23.
- Itens **[v0.5]** substituem regras anteriores deste guia. Na v0.5 o site deixou de usar seções claras; desde a v0.8.37 elas voltaram, no tom neutro, nas páginas de produto e nas institucionais (0.1, 2.3). Home e páginas de serviço seguem só no preto.
- A seção 0.1 resume o padrão do site publicado [v0.8.75]. Quando uma regra antiga de outra seção disser outra coisa, vale o resumo.
- Para ver um padrão antes de aplicá-lo, abra a página correspondente do PDF (sumário na página 2) ou o Figma.
- Mudanças aprovadas no site atualizam este arquivo, o Figma e o PDF juntos. Uma mudança de identidade (cor, tipografia, logo) também sobe para o manual.
- Itens **[PENDENTE]** dependem de material ou decisão do usuário (seção 19).
- Nenhum texto produzido para o site usa o travessão longo (manual, seção 14).

**Governança [v0.6]:**

- O site importa `design-system/tokens.css`. Nenhuma página define ou copia valores de token.
- `node scripts/check-ds.mjs` compara o site com as regras. Ele roda a cada edição feita pelo Claude Code, a cada commit e a cada envio ao GitHub.
- Toda divergência nova tem duas saídas: **seguir o design system** (corrigir o site) ou **mudar a rota** (alterar o design system).
- Mudar a rota exige, na mesma entrega: alterar `tokens.css` ou este guia, subir a versão no campo Status, registrar uma evolução `E##` na seção 18 com o motivo e espelhar no Figma. Mudança de identidade (cor, tipografia, logo) também sobe para o manual.
- `design-system/pendencias.json` lista as divergências anteriores à v0.6 que ainda aguardam decisão. A lista só pode diminuir (seção 19, P11).
- O verificador cobre regras objetivas. Direção, composição e conteúdo continuam na revisão pelo checklist da seção 20.
- O PDF é um retrato da v0.4 e só é reexportado em versão fechada.
- A arquitetura de comunicação e marketing (base institucional, manuais, regras editoriais, skills) está no submódulo privado `rumo-cowork/`. Nada dele é copiado para fora do submódulo, porque este repositório é público (ver `CLAUDE.md`).

**Onde ver cada padrão no PDF** (`Designer Gráfico/output/2026-10-22-design-system-site/Rumo-Solucoes-Design-System-Site-v0.4.pdf` (pasta Rumo-cowork do OneDrive; as saídas não estão no repositório)):

| Seção deste documento | Páginas do PDF |
|---|---|
| 1. Direção criativa | 3 e 4 |
| 2. Cor | 5 a 8 |
| 3. Tipografia | 9 a 11 |
| 4 e 5. Grid, espaço e forma | 12 e 13 |
| 8.8 Luz direcional | 14 |
| 8. Efeitos e texturas | 15 e 16 |
| 7. Imagem | 17 |
| 6. Iconografia | 18 |
| 9. Movimento e catálogo | 19 e 20 |
| 8.11 Efeitos interativos | 21 a 23 |
| 10. Componentes (01 a 14) | 24 a 33 |
| 11. Biblioteca de seções | 34 a 38 |
| 12. Template Home | 39 |
| 16. Tokens | 40 |
| 20. Checklist de página | 41 |

### 0.1 Padrão do site publicado [v0.8.75, E113]

Retrato do que está no ar em rumosolucoes.com, medido nas 19 páginas publicadas em 2026-12-22 (commit `54310a6`, tela de 1440 px, estilos calculados pelo navegador). Use este resumo como ponto de partida de qualquer página nova; os detalhes ficam nas seções citadas. O que destoa do padrão está nas pendências P14 a P17 (seção 19), à espera de decisão.

**Botões (10.1)**

| Item | No ar |
|---|---|
| Formato | Pílula (`radius-pill`), texto `button` (15 px, 500, -0,005em), seta `ico` à direita, 10 px entre texto e seta |
| Tamanhos | `lg`, igual ao padrão: 52 px de altura e 26 px de padding · `sm`: 40 px, 18 px e texto `small` (14 px) |
| Primário | Fundo `brand` (#00ACE5), texto `on-brand` (preto puro, 8:1) |
| Primário com luz | `btn-primary btn-luz`: mesmo visual do primário; a luz `light-near` → `light-core` dá uma volta pela borda ao entrar na tela e gira em loop sob o cursor. Só no CTA principal do hero |
| Secundário | Transparente, contorno interno de 1 px em branco a 16% (34% no hover), texto `fg`. Na faixa clara, contorno `border-strong`; no painel azul, contorno branco a 55% |
| Pares | Hero: `btn-primary btn-luz lg` + `btn-secondary lg` · Card final: `btn-primary lg` + link com seta · Menu: `btn-primary sm` "Diagnóstico gratuito" · Cards e verso de card: `sm` |
| Ação em lista | Pílula de 52 px com contorno, como o secundário, e ao lado um círculo de 52 px em `brand` com a seta (lista de Desafios da Home) |

**Tipografia (3)**

| Item | No ar |
|---|---|
| Famílias | Inter em títulos, texto e interface; Geist Mono em top headlines, rótulos e títulos de coluna do rodapé. Plus Jakarta Sans só no wordmark em vidro (2.8) |
| Pesos | 400 e 500. 600 só em detalhes de interface (3.2). 300 só nos números dos Desafios da Home |
| Título do hero | Depende da página (3.3): `display` 80 px no Contato e na 404; `hero-wide` 60 px na Home, Terceirização, Softwares e Política de Qualidade; `h1` 64 px na IA, Privacidade e Blog; `h2` 48 px quando o hero tem foto (Infraestrutura, páginas de produto, Sobre) |
| Título de seção | `h2` (48 px, 500, -0,04em) em todas as páginas: `heading-gradient` com um trecho em `brand-text` no preto; preto sólido no claro |
| Títulos de card | `h3` 28 px nos cards grandes e `h4` 20 px nos cards, em 500 e `fg` |
| Texto | `lead` 20 px (1,55) · `body` 17 px (1,6) · `small` 14 px · `caption` 13 px. Texto de apoio em `fg-muted`: #A1A1A1 no preto, #3D3D3D no claro |
| Top headline | Bolinha de 6 px em `brand` + Geist Mono 12 px, caixa alta, +0,06em, `fg-muted`, sem caixa em volta (10.3) |
| Mínimo | 12 px. Abaixo disso, só dentro de telas ilustrativas (mockups da Softwares e Aplicativos) |

**Cores (2)**

| Superfície | Onde | Cores |
|---|---|---|
| Preto puro | Todas as páginas marcam `data-fundo="preto-puro"`. Home e páginas de serviço inteiras; hero, Desafio, Resultados e card final dos produtos; cabeçalho dos artigos; Contato e Política de Privacidade | Fundo #000000 (`ink-950` vale `ink-1000`); cards em degradê `ink-925` → `ink-1000`; texto branco, `ink-400` e `ink-500`; ciano `rumo-500` em botões, trecho do título, bolinhas e ícones |
| Claro neutro | Faixas claras dos produtos, da Sobre, da Política de Qualidade e do Blog (`data-tom="neutro"`) | Branco `ink-0` e cinza `ink-50`, alternados; títulos pretos; texto `ink-600` e `ink-550`; bordas `ink-200` e `ink-300`; números de tópico em `brand-text` |
| Azul chapado | Ações internas da Sobre; duas faixas da Política de Qualidade | `azul-600` e `azul-700` com texto branco; `marinho-950` na faixa da missão da Qualidade |
| Capa viva | Sobre e Blog | Degradê `capa-*` em WebGL |
| Gelo | Card "Quem somos" da Home e faixa final da Sobre | `ice-0` → `ice-50` |

**Textura (8.1)**

Em todas as páginas, numa camada fixa acima do conteúdo e abaixo do menu: linhas de 1 px a cada 3 px a 2,8% e grão SVG a 6% em `overlay`, deslocando em 7 passos a cada 1,4 s (parado com movimento reduzido). Nas faixas claras as linhas usam `fg`, então ficam escuras. Cards no preto ficam no degradê `ink-925` → `ink-1000`, sem contorno ou com fio `border`. Grade de pontos com luz que segue o cursor só nos destaques: card final e hero da IA.

**Fotografia (7)**

| Uso | No ar |
|---|---|
| Foto de fundo do hero | Home, Infraestrutura e Política de Qualidade: a foto cobre o hero, com véu preto da esquerda e da base; texto e botões embaixo, à esquerda |
| Foto em card (padrão) | Caixa com `radius-lg` (12 px), sem fade e sem contorno. Foto do hero dos produtos e capa do artigo em `radius-panel` (24 px). Sobre, Contato e Blog em 16 a 20 px |
| Mosaico | Fotos de proporções diferentes lado a lado: Tradição no setor financeiro (Home), Ações internas e Rumo em Movimento (Sobre) |
| Origem | Fotos reais do time quando a pessoa é da Rumo (Sobre, Contato, Política de Qualidade, Terceirização); banco de imagens Magnific, com a identidade escura e azul, nos serviços, produtos e Home; telas reais dos sistemas nos produtos, com nomes desfocados |
| Tratamento | Escuro e frio, pessoas sem olhar para a câmera (exceto retratos reais autorizados); leve dessaturação (`saturate(.8) contrast(1.04)`) quando a foto destoa do conjunto; nunca filtro colorido |
| Logos de clientes | Brancos monocromáticos no preto (`brightness(0) invert(1)`), em faixa que corre; coloridos só na Política de Qualidade |

**Diagramação (4, 5)**

| Item | No ar |
|---|---|
| Container | 1440 px, margens `clamp(16px, 5,5vw, 80px)` (ou a área segura do celular, se maior), grid de 12 colunas |
| Ritmo | `section-y` entre seções (160 px; 158 px numa tela de 1440); `section-y-tight` (115 a 128 px) em faixas curtas e no fim do hero |
| Raios | 12 px em cards e mídias; 24 px em painéis (card final, foto do hero dos produtos, foto do NOC, capa do artigo); pílula em botões e tags; círculo em discos de ícone e avatares; 16 e 20 px só nas páginas claras institucionais (Sobre, Contato, Blog) |
| Cabeçalho de seção | Varia de uma seção para a seguinte (4.6): título à esquerda e texto à direita alinhados pela base, centrado, empilhado ou título com o conteúdo ao lado |
| Fim da página | Home, serviços e produtos: perguntas frequentes (S13) → card final (S14) → rodapé. A Terceirização termina no formulário; o Blog, na paginação |

---

## 1. Direção criativa

### 1.1 Conceito: "a rota"

**Rumo** significa direção, curso, orientação. O posicionamento da empresa é ser a **parceira de continuidade tecnológica**, com a síntese *"confiança de banco, velocidade de startup"*.

O site traduz isso em um conceito visual único:

> **O site é um instrumento de navegação.** Uma base escura, sóbria e precisa (a confiança de banco), atravessada por rotas que se desenham com movimento preciso (a velocidade de startup).

Esse conceito organiza todas as decisões:

| Ideia | Tradução visual |
|---|---|
| Direção / rumo | Linhas de rota com nós, que se desenham conforme o scroll |
| Alcance e continuidade | Mapa da operação: rede viva de squads, sistemas, nuvem e IA (substitui o globo na v0.4) |
| Precisão de missão crítica | Camada HUD: cantoneiras, réguas, cruzes de registro, rótulos técnicos (aprovada nas capas pessoais HUD) |
| Confiança | Dark profundo, tipografia contida, muito espaço negativo, números reais |
| Velocidade | Movimento rico, porém exato: revelações curtas, sem bounce, sem excesso |

### 1.2 Três níveis de leitura

Toda seção é montada em três níveis, sempre nesta ordem de força (aprendizado das peças HUD aprovadas):

| Nível | O que é | Peso visual |
|---|---|---|
| **1º · Mensagem** | Título, número protagonista ou imagem principal | Máximo. Um só por seção |
| **2º · Conteúdo e marca** | Texto de apoio, cards, CTA, logos, mockups | Médio |
| **3º · Camada técnica** | Grão, dot grid com spotlight, mapa de rede, rotas, HUD, rótulos mono | Mínimo. Percebida, não lida |

Se o 3º nível compete com o 1º, ele está forte demais.

### 1.3 Referência de linguagem: sites feitos em Framer

A direção pede um site no padrão dos melhores templates e sites feitos em Framer. Do repertório, **aproveitar**:

- tipografia display muito grande, com tracking negativo e peso médio;
- scroll suave e revelações de texto por linha;
- seções com scroll travado (sticky) contando uma história em etapas;
- grids "bento" assimétricos;
- bordas que acendem sob o cursor (spotlight);
- contadores, marquees e transições de página;
- spotlight que acompanha o cursor dentro dos cards [v0.5].

**Não aproveitar** (clichês do gênero que descaracterizam a Rumo):

- gradientes mesh em roxo, rosa ou laranja (roxo e laranja são proibidos pelo manual);
- glassmorphism por todo lado;
- 3D genérico de "blob" colorido ou esferas cromadas sem conceito;
- texto em contorno (outline);
- cursor customizado substituindo o cursor do sistema no site inteiro;
- excesso de efeitos simultâneos na mesma dobra.

### 1.4 Princípios

1. **Uma ideia por dobra.** Cada viewport tem um protagonista.
2. **Escuro com profundidade, nunca chapado.** Degradê radial curto + grão em todo fundo escuro.
3. **O ciano aponta.** Ele guia o olho para a ação, o ícone, a rota e a frase final do manifesto [v0.7]. Não preenche áreas. No título, marca só o trecho mais importante, em `brand-text` sólido, sobre o degradê `heading-gradient` [v0.8.17, E52] (3.4). **Exceção [v0.8.13]:** no hero da Home, a 1ª frase do título fica em `brand-text`; no subtítulo, os quatro serviços ficam em `brand-text`; e a rede do fundo mostra balões curtos de serviço, cada serviço numa cor (terceirização em `brand-text`, desenvolvimento em `neon-violet`, aplicativos em `dm-rose`, soluções com IA em `neon-green`, suporte em `dm-amber`), por pedido do usuário (E48). Os cards de serviços da S19 seguem em azul, com a luz girando pela borda em revezamento, um card por vez.
4. **Movimento com função.** Toda animação revela hierarquia, mostra causa e efeito ou dá retorno a uma ação.
5. **Prova antes de promessa.** Números reais, cases reais, fotos reais, produtos reais.

### 1.5 O que já foi reprovado e não pode voltar

Registro das reprovações do usuário em peças anteriores que se aplicam ao site:

- ciano em blocos chapados (fundos, pills cheias, faixas largas); exceção [v0.8.42, E78]: as duas faixas azuis da Política de Qualidade, chapadas no `azul-600` (`#0077CC`) e no `azul-700` (`#0066CC`) com texto branco, nunca no ciano `rumo-500`;
- variações de azul em módulos sobre fundo preto;
- quadrados ou cards brancos chapados sobre fundo preto;
- branco puro encostado em preto puro sem cinza intermediário;
- ícones de biblioteca centralizados em células iguais (cara de "seletor de ícones" ou template);
- todos os elementos com o mesmo peso, sem ponto focal;
- glow aplicado sobre o logo ou o símbolo;
- luz feita com círculo ciano em desfoque gaussiano (parece mancha, não luz; use a anatomia da seção 8.8);
- logo ou símbolo em contorno no lugar do preenchimento;
- efeito de papel recortado e sombras falsas;
- mistura de várias famílias tipográficas na mesma tela (Satoshi + serifa itálica + mono, carrossel v2);
- diagramação diferente a cada tela de uma mesma série;
- cinza claro opaco brigando com o preto ("usar o preto direito");
- selo dentro de tarja ou caixa escura;
- clip-art (chips, robôs, cadeados genéricos).

**Exceção [v0.8.19]:** na seção Diferenciais da nova Home, os três quadros dos selos (ISO 9001, GPTW e Microsoft Partner) têm fundo chapado em preto puro (`ink-1000`, #000000), contorno `border-strong` e a pílula do tipo no canto, por decisão do usuário (E54). Ficam liberados ali o preto puro encostado no branco dos selos e o selo dentro de caixa escura. **[v0.8.20]** Na nova Home, tudo o que era #050505 passa a preto puro (E55), pelo escopo `[data-fundo="preto-puro"]` de `tokens.css`, que faz `ink-950` e `bg` valerem `ink-1000`; o preto puro encostado no branco fica liberado nessa página. Nas demais páginas, `bg` continua `ink-950` e as duas proibições continuam valendo.

**Exceção [v0.8.22]:** no card do SGAE da seção de produtos da nova Home, a tela é a peça clara do próprio produto enviada pelo usuário (E57), no lugar da tela desenhada. Vale só para essa peça.

**Exceção [v0.8.14]:** o card "Quem somos" da nova Home é claro sobre o preto, por decisão do usuário (E49). Usa o degradê de fundo claro da 2.6 (`ice-0` → `ice-50`), raio `radius-panel`, texto em `ice-900` e `ice-500` e link que vai para `rumo-700` no hover. Fora dele, continuam proibidos os cards brancos sobre o preto.

**Exceção [v0.7]:** o fundo da S03 passa a ciano enquanto a seção fica travada na tela, por decisão do usuário (E30). Fora desse efeito, o ciano continua proibido como fundo chapado.

---

## 2. Cor

### 2.1 Primitivas

As primitivas são a paleta bruta. Componentes **nunca** usam primitivas diretamente: usam as semânticas da seção 2.2.

#### Neutros escuros (`ink`) [EVOLUÇÃO]

O manual tem três tons escuros (#050505, #171717, #262626). Um site precisa de degraus para fundo, superfície, hover, borda e desabilitado. A escala abaixo mantém os três tons oficiais e acrescenta os intermediários já usados nas peças aprovadas (#121212 → #080808 da capa 01; #2E2E2E das linhas).

| Token | HEX | Papel |
|---|---|---|
| `ink-1000` | `#000000` | Preto puro: fundo dos quadros dos selos da Home [v0.8.19, E54] e, na página inteira, no lugar de todo `ink-950` (`data-fundo="preto-puro"`), primeiro na Home [v0.8.20, E55] e, desde a v0.8.36 (E72), em todas as páginas |
| `ink-950` | `#050505` | Fundo base (oficial). No site, todas as páginas marcam `data-fundo="preto-puro"` e o `ink-950` vale `ink-1000` [v0.8.75, 0.1]; o #050505 segue nas peças fora do site |
| `ink-925` | `#0B0B0B` | Fundo afundado, rodapé, fim do degradê |
| `ink-900` | `#121212` | Início do degradê radial de fundo |
| `ink-850` | `#171717` | Superfície: cards, painéis, inputs (oficial) |
| `ink-800` | `#1E1E1E` | Superfície elevada, hover de card |
| `ink-750` | `#262626` | Borda e divisor (oficial) |
| `ink-700` | `#2E2E2E` | Borda forte, hover de borda |
| `ink-600` | `#3D3D3D` | Desabilitado, trilhas inativas. No claro neutro, texto de apoio (`fg-muted`, 10,9:1 no branco) [v0.8.37, E73] |
| `ink-500` | `#858585` | Texto terciário: legendas, metadados |
| `ink-400` | `#A1A1A1` | Texto secundário: corpo (oficial) |
| `ink-550` | `#616161` | Tom neutro [v0.8.37, E73]: texto de apoio no branco, só nas páginas de produto |
| `ink-300` | `#CFCFCF` | Tom neutro [v0.8.37, E73]: borda forte no claro |
| `ink-200` | `#E3E3E3` | Tom neutro [v0.8.37, E73]: borda no claro |
| `ink-100` | `#EDEDED` | Tom neutro [v0.8.37, E73]: hover do botão branco, fundo de ícone no claro |
| `ink-50` | `#F4F4F4` | Tom neutro [v0.8.37, E73]: faixa cinza clara |
| `ink-0` | `#FFFFFF` | Texto principal (oficial) |

**Tom neutro das faixas claras [v0.8.37, E73; v0.8.41, E77].** Nas páginas de produto e na Política de Qualidade (`<html data-tom="neutro">`, tokens.css seção 4), o preto segue o padrão do site (ciano nos botões, nos trechos destacados, nas top headlines e no card final). As faixas claras usam branco `ink-0` e cinza `ink-50` no lugar do gelo, texto `ink-1000`/`ink-600`/`ink-550`, bordas `ink-200`/`ink-300`, e os títulos ficam 100% pretos, sem trecho em cinza ou azul. Os números de tópico (01, 02, 03) ficam em `brand-text`, azul.

#### Ciano (`rumo`) [EVOLUÇÃO]

Uma única cor de marca, com degraus **apenas para estados de interação**. Os degraus não são cores decorativas e nunca aparecem lado a lado como paleta (reprovação: "variação de azul no fundo preto ficou horrível").

| Token | HEX | Papel |
|---|---|---|
| `rumo-400` | `#33BDEA` | Hover do botão primário |
| `rumo-500` | `#00ACE5` | **Cor oficial de marca** |
| `rumo-600` | `#0096C7` | Pressionado (active) |
| `rumo-700` | `#00759C` | Ciano para texto sobre fundo claro (oficial do Modo claro) |
| `rumo-800` | `#005A78` | Pressionado sobre fundo claro |
| `azul-600` | `#0077CC` | [v0.8.42, E78] Fundo chapado das duas faixas azuis da Política de Qualidade, com texto branco (4,66:1, AA). Não usar em outra página nem como cor de texto ou detalhe. Faixa "Com a Rumo" (S03b) |
| `azul-700` | `#0066CC` | [v0.8.42, E78] Fundo chapado da faixa do tempo de mercado (S09) da Política de Qualidade, com texto branco (5,6:1, AA). Mesmas restrições do `azul-600` |
| `marinho-950` | `#0A1628` | [v0.8.42, E78] Fundo da faixa da missão (S03) da Política de Qualidade, no lugar do preto. Só nessa página |
| `capa-950` | `#00001A` | [v0.8.48, E86] Cor mais escura do degradê vivo da capa da página Sobre (shader da referência Sterling). Só nessa capa |
| `capa-700` | `#0043FA` | [v0.8.48, E86] Azul do degradê vivo da capa da página Sobre. Só nessa capa |
| `capa-600` | `#005EFF` | [v0.8.48, E86] Azul do degradê vivo da capa da página Sobre. Só nessa capa |
| `capa-300` | `#00DDFF` | [v0.8.48, E86] Ciano do degradê vivo da capa da página Sobre. Só nessa capa |
| `rumo-a08` | `rgba(0,172,229,.08)` | Fundo de tag ativa, hover sutil |
| `rumo-a16` | `rgba(0,172,229,.16)` | Anel de foco em input |
| `rumo-a28` | `rgba(0,172,229,.28)` | Borda de elemento ativo |

#### Neutros frios claros (`ice`)

Herdados do Modo claro do manual (seção 1.4), com um acréscimo para legenda.

| Token | HEX | Papel |
|---|---|---|
| `ice-0` | `#FFFFFF` | Fundo claro (início do degradê) |
| `ice-50` | `#F2F8FB` | Fim do degradê claro, superfície alternada |
| `ice-100` | `#EAF7FC` | Superfície azul-gelo: tags, faixas leves |
| `ice-150` | `#E4F4FA` | Superfície azul-gelo alternativa |
| `ice-200` | `#D8E5EB` | Linhas, divisores, contornos de card |
| `ice-300` | `#C6E8F4` | Borda azul-gelo |
| `ice-500` | `#5B6B73` | Texto terciário no claro [EVOLUÇÃO: substitui o #8C8C8C, que tem contraste 3,4:1 e falha no AA] |
| `ice-700` | `#24323A` | Texto de corpo no claro |
| `ice-900` | `#0A1419` | Texto principal no claro |

#### Funcionais

| Token | HEX | Uso |
|---|---|---|
| `success` | `#13C71A` | Status real (Ativo, Enviado, Online). Nunca decorativo (manual 2.3) |
| `success-on-light` | `#0B7A10` | Mesmo papel, sobre fundo claro [EVOLUÇÃO] |
| `error` | `#F2555A` | Erro de formulário e validação, sobre escuro [EVOLUÇÃO] |
| `error-on-light` | `#C4262E` | Erro sobre fundo claro [EVOLUÇÃO] |

Vermelho existe **somente** como feedback de erro em formulário. O manual proíbe vermelho decorativo, e isso continua valendo. Não há cor de "aviso" (amarelo ou laranja): avisos usam ciano + ícone. **Exceção [v0.8.23]:** o laranja da marca DataCar aparece dentro da peça do produto no card do DataCar da nova Home, por decisão do usuário (E58); não vira token nem cor do site.

### 2.2 Semânticas

São estes nomes que os componentes usam. Cada um muda de valor conforme a superfície da seção (`data-surface="dark"` ou `"light"`).

> **[v0.5]** O site usa só a coluna Dark. A coluna Light fica para interfaces de produto que já são claras (mockups fiéis) e para peças fora do site.

| Token semântico | Dark (padrão) | Light (fora do site) |
|---|---|---|
| `bg` | `ink-950` | `ice-0` |
| `bg-sunken` | `ink-925` | `ice-50` |
| `surface` | `ink-850` | `ice-0` + borda `ice-200` |
| `surface-raised` | `ink-800` | `ice-0` + sombra `md` |
| `surface-tint` | `rumo-a08` | `ice-100` |
| `border` | `ink-750` | `ice-200` |
| `border-strong` | `ink-700` | `ice-300` |
| `fg` | `ink-0` | `ice-900` |
| `fg-muted` | `ink-400` | `ice-700` |
| `fg-subtle` | `ink-500` | `ice-500` |
| `brand` | `rumo-500` | `rumo-500` |
| `brand-hover` | `rumo-400` | `rumo-400` |
| `brand-pressed` | `rumo-600` | `rumo-600` |
| `brand-text` | `rumo-500` | `rumo-700` |
| `heading-secondary` | `ink-500` | `ice-500` |
| `heading-gradient` [v0.8.17] | radial na diagonal, `ink-0` (alto, à esquerda) a `ink-500` (embaixo, à direita) | `ice-900` sólido |
| `fg-unlit` | branco 22% | `ice-900` 22% |
| `surface-soft` | `ink-850` | `ice-100` |
| `surface-soft-alt` | `ink-800` | `ice-50` |
| `disc` | `ink-800` | `ice-900` |
| `on-brand` | `ink-950` | `ink-950` |
| `focus-ring` | `rumo-500` | `rumo-700` |
| `success` | `success` | `success-on-light` |
| `error` | `error` | `error-on-light` |

### 2.3 Proporção no site

| Superfície | Proporção aproximada |
|---|---|
| Seções escuras | 75% fundos `ink` · 18% textos (branco e cinzas) · 5% ciano · 2% funcionais |
| Home e páginas de serviço [v0.5, v0.8.75] | 100% no preto puro. Nenhuma seção clara: o ritmo entre seções vem de espaço, fios de 1px que esmaecem nas pontas e mudanças de densidade dos efeitos |
| Páginas de produto [v0.8.37, E73] | Preto no hero, no Desafio, nos Resultados e no card final; faixas claras neutras (branco `ink-0` e cinza `ink-50`, alternados) no meio. Cerca de metade da página em cada superfície |
| Páginas institucionais [v0.8.75] | Sobre: página clara com a capa viva, uma faixa `azul-600` e o fim no gelo. Política de Qualidade: hero com foto, faixas azuis, marinho e cinza. Blog: capa e lista claras; artigo com cabeçalho preto e corpo branco. Contato e Política de Privacidade: preto (o Contato tem a versão clara opcional, E109) |
| Card "Quem somos" [v0.8.14] | Exceção: card claro (fundo claro da 2.6) dentro da seção escura, com o preto em volta. Não é seção clara: a página continua no preto (E49) |
| S03 travada [v0.7] | Exceção: durante o pin, o fundo vai do preto ao ciano e volta ao preto antes de soltar. Sobre o ciano, texto em `on-brand` (#050505), frase final em branco, provas pretas (E30) |

### 2.4 Contrastes verificados (WCAG 2.2)

| Texto | Fundo | Contraste | Resultado |
|---|---|---|---|
| `#FFFFFF` | `#050505` | 19,8:1 | AAA |
| `#A1A1A1` | `#050505` | 7,9:1 | AAA |
| `#A1A1A1` | `#171717` | 6,9:1 | AA |
| `#858585` | `#050505` | 5,5:1 | AA |
| `#858585` | `#171717` | 4,9:1 | AA |
| `#00ACE5` | `#050505` | 7,8:1 | AAA |
| `#050505` | `#00ACE5` (botão) | 7,8:1 | AAA |
| `#FFFFFF` | `#00ACE5` (botão) | 2,6:1 | **Falha.** Texto de botão ciano é sempre `#050505` [EVOLUÇÃO: o manual 5 permitia branco 600+] |
| `#00759C` | `#FFFFFF` | 5,2:1 | AA |
| `#0A1419` | `#FFFFFF` | 18,6:1 | AAA |
| `#24323A` | `#FFFFFF` | 12,9:1 | AAA |
| `#5B6B73` | `#FFFFFF` | 5,5:1 | AA |
| `#F2555A` | `#050505` | 6,0:1 | AA |
| `#C4262E` | `#FFFFFF` | 5,7:1 | AA |
| `#0B7A10` | `#FFFFFF` | 5,5:1 | AA |
| `#FFFFFF` | `#000000` (preto puro, todas as páginas) [v0.8.75] | 21:1 | AAA |
| `#A1A1A1` | `#000000` | 8,1:1 | AAA |
| `#858585` | `#000000` | 5,7:1 | AA |
| `#000000` | `#00ACE5` (botão primário no preto puro) | 8,0:1 | AAA |
| `#000000` | `#F4F4F4` (título na faixa cinza) | 19,1:1 | AAA |
| `#3D3D3D` | `#FFFFFF` (texto de apoio no claro neutro) | 10,9:1 | AAA |
| `#3D3D3D` | `#F4F4F4` | 9,9:1 | AAA |
| `#616161` | `#FFFFFF` | 6,2:1 | AA |
| `#616161` | `#F4F4F4` | 5,6:1 | AA |
| `#00759C` | `#F4F4F4` (número de tópico na faixa cinza) | 4,7:1 | AA |
| `#FFFFFF` | `#0077CC` (faixa azul) | 4,7:1 | AA |
| `#00ACE5` | `#FFFFFF` | 2,6:1 | **Falha** em texto. No branco, o ciano só aparece em bolinhas, ícones e botões com texto preto; a exceção é o Blog (E106) |

No preto, `#3D3D3D` e `#262626` nunca levam texto: são só estrutura. No claro neutro, `#3D3D3D` (`ink-600`) é o texto de apoio [v0.8.75].

### 2.5 Acentos de produto [EVOLUÇÃO]

Decisão: **base Rumo + acento do produto.** Nas páginas de produto, a estrutura (fundo, tipografia, navegação, rodapé, grid) continua Rumo. Só o token `accent` muda, dentro do escopo da página (`data-produto="..."`).

O acento substitui o ciano **somente** em: eyebrow e tags da página, ícones de destaque, palavras destacadas no título, indicador de abas, luz de topo dos cards e do hero da página e CTA primário da página. A navegação global e o rodapé continuam em ciano Rumo.

| Produto | `accent` (sobre escuro) | `accent-text` (sobre claro) | `on-accent` | Status |
|---|---|---|---|---|
| Rumo (padrão) | `#00ACE5` | `#00759C` | `#050505` | Definido |
| PriceFleet | `#009844` | `#007A37` | `#050505` | Definido a partir da identidade do produto (`rumo-cowork/knowledge/rumo.md` 14.1). Apoio: `#2C3E4F` |
| Rumo AI | `#00ACE5` | `#00759C` | `#050505` | Usa a identidade da marca mãe até haver assets próprios **[PENDENTE]** |
| Sófi | a definir | a definir | a definir | **[PENDENTE]** |
| Genial | a definir | a definir | a definir | **[PENDENTE]** |
| SGAE | a definir | a definir | a definir | **[PENDENTE]** |
| Telemedicina Veterinária | a definir | a definir | a definir | **[PENDENTE]** |

Regras:

- O verde do PriceFleet é cor de marca do produto, não status. Na página do PriceFleet, não usar o verde de status `#13C71A` para evitar confusão.
- Texto sobre o verde PriceFleet: `#050505` (5,4:1). Branco falha (3,8:1).
- A tipografia do produto (Nunito Sans no PriceFleet) **não** entra no site Rumo. O logo do produto entra como arquivo oficial.
- Um acento novo só entra com contraste verificado nas duas superfícies.

### 2.6 Degradês permitidos

| Degradê | Especificação | Uso |
|---|---|---|
| Fundo escuro | radial a partir do topo central: `#121212` → `#0B0B0B` → `#050505` | Fundo de toda seção escura |
| Fundo claro | radial curto a partir do canto superior esquerdo: `#FFFFFF` → `#F2F8FB` | Fundo de toda seção clara |
| Fade de imagem | radial ou linear de transparente → `bg` da seção | Integrar foto, vídeo ou 3D ao fundo |
| Luz direcional | fonte #F2FBFF → núcleo #7FD8F5 → corpo #00ACE5 → queda #005A78 → transparente, em Screen | Borda de topo, controles acesos, nós acesos (seção 8.8). Nunca elipse desfocada |
| Fio que esmaece | linear `rumo-500` 100% → 0% em linha de 1px | Divisores de destaque, linhas de rota |

Proibidos: ciano → verde em área grande, azuis antigos, arco-íris, mesh colorido, qualquer degradê que use roxo ou laranja.


### 2.7 Cores originais das tecnologias [v0.7]

Os logos da faixa de tecnologias (S10b) aparecem na cor oficial de cada marca, por decisão do usuário (E29). As cores valem só para o logo da faixa (`.tech`); o nome da tecnologia segue em cinza e vai para branco no hover. O verificador recusa o uso em qualquer outro lugar. Tecnologias sem logo livre (COBOL, SQL Server, IBM DB2, Azure) mantêm o ícone genérico em cinza.

| Token | Cor | Tecnologia |
|---|---|---|
| `logo-java` | `#ED8B00` | Java |
| `logo-dotnet` | `#512BD4` | .NET |
| `logo-python` | `#3776AB` | Python |
| `logo-javascript` | `#F7DF1E` | JavaScript |
| `logo-php` | `#777BB4` | PHP |
| `logo-angular` | `#DD0031` | Angular |
| `logo-react` | `#61DAFB` | React |
| `logo-oracle` | `#F80000` | Oracle |
| `logo-mysql` | `#4479A1` | MySQL |
| `logo-mongodb` | `#47A248` | MongoDB |
| `logo-postgresql` | `#4169E1` | PostgreSQL |
| `logo-aws` | `#FF9900` | AWS |
| `logo-googlecloud` | `#4285F4` | Google Cloud |
| `logo-docker` | `#2496ED` | Docker |
| `logo-kubernetes` | `#326CE5` | Kubernetes |
| `logo-n8n` | `#EA4B71` | n8n |
| `logo-claude` | `#D97757` | Claude |
| `logo-gemini` | `#8E75B2` | Gemini |
| `logo-redis` | `#DC382D` | Redis |
| `logo-googledrive` | `#4285F4` | Google Drive [v0.8.4] |
| `logo-outlook` | `#0078D4` | Outlook [v0.8.4] |
| `logo-deepseek` | `#4D6BFE` | DeepSeek [v0.8.4] |

**Faixa de tecnologias da página de IA [v0.8.4]:** no hero da página de Inteligência Artificial, a mesma faixa `.tech` mostra as ferramentas dos agentes (n8n, Google Drive, JSON, Gemini, ChatGPT, Outlook, DeepSeek, GitHub, AWS, Claude Code, GitHub Copilot e Cursor), lista definida pelo usuário (E39). Marcas cuja cor oficial é preta ou escura demais para o fundo (JSON, OpenAI, GitHub, GitHub Copilot, Cursor) aparecem em branco (`fg`), como a própria marca orienta para fundos escuros.


### 2.8 Wordmark em vidro [v0.8]

Usado só na S19, por decisão do usuário (E31). **Exceção [v0.8.18]:** na seção Diferenciais da nova Home, o **símbolo** em vidro 3D (sem as letras RUMO) aparece sozinho ao lado do card dos selos, com a mesma geometria, material e luz da S19, girando 360° em 40 s; com movimento reduzido fica parado, e abaixo de 961px não aparece (E53). Vem do arquivo `logo-3d-vidro/index.html` entregue por ele: letras RUMO em texto com degradê prateado e o símbolo em vidro 3D (WebGL). Os tokens ficam em `tokens.css` e o verificador recusa o uso fora de `.vb`.

| Token | Valor | Uso |
|---|---|---|
| `font-wordmark` | Plus Jakarta Sans 500 | Letras RUMO e "Soluções" do wordmark |
| `wordmark-from` | `#F2F2F4` | Topo do degradê das letras |
| `wordmark-to` | `#9A9CA3` | Base do degradê das letras |
| `wordmark-sub` | `#8D8F96` | "Soluções" |
| `wordmark-size` | `clamp(64px, 22vw, 330px)` | Lado do quadro do símbolo; as letras medem 0,78 desse valor |

### 2.9 Neon dos modelos de contratação [v0.8.3]

Usado só nos cards de modelo de contratação da página de Terceirização, por decisão do usuário (E38). Cada card é preto profundo e tem um neon próprio no lugar do ciano: eyebrow, ícone do cabeçalho, checks da lista, destaque do painel de exemplo, CTA primário e contorno.

| Token | Valor | Card |
|---|---|---|
| `brand` | `#00ACE5` | Alocação individual |
| `color-neon-green` | `#3DDC97` | Squad dedicada |
| `color-neon-violet` | `#9B8CFF` | Escopo fechado |

Regras:

- Texto sobre o neon: `#050505` (verde 11,5:1; violeta 7,4:1). Sobre o preto, os dois passam de 7:1.
- O verde não é status: não usar `success` nesses cards nem o neon verde para indicar estado.
- Fora desses três cards, o site segue só no ciano. **Exceção [v0.8.4]:** na página de Inteligência Artificial, as três áreas de agentes usam a mesma trinca (Vendas e marketing em ciano, Operações e processos em verde, Inteligência e decisão em violeta), na borda animada do card de área selecionado e do agente aberto e no ícone e na seta do card de área (E39). **Exceção [v0.8.15]:** na nova Home, o ícone de cada card de Serviços tem uma cor própria: Outsourcing em `brand`, Infraestrutura em `color-neon-green`, Cibersegurança em `dm-amber`, Desenvolvimento de software em `dm-indigo`, Aplicativos em `color-neon-violet` e Inteligência artificial em `dm-teal`. A cor vale só para o traço do ícone; o quadro do ícone, o título, o link e o brilho do hover seguem no ciano. Sem vermelho (`dm-rose`), que segue reservado a erro (E50). **Exceção [v0.8.40]:** na seção "Por que a Rumo" da Terceirização, os seis ícones ficam num círculo com o tratamento dos ícones de Serviços da Home: fundo `color-ink-900`, fio `border` e só o traço do ícone na cor própria, na ordem `brand`, `color-neon-green`, `dm-amber`, `dm-indigo`, `color-neon-violet` e `dm-teal`. O círculo não acende; o brilho do card no hover segue no ciano (E76).

---

### 2.10 Interface do WhatsApp nas ilustrações [v0.8.4, v0.8.6]

Para ilustrar conversas de agentes de IA, a página de Inteligência Artificial usa o modelo real do WhatsApp (tema claro), por decisão do usuário (E39): o preto sobre preto não dava impacto e confundia a conversa com o texto da página. Desde a v0.8.6 (E41) a interface é a do WhatsApp Web em tela cheia (`.wweb`: lista de conversas à esquerda, conversa à direita), como um mockup fiel (7.5); o branco é a própria tela, nunca um card branco vazio (1.5). As cores valem só dentro da tela; fora dela o site segue a paleta Rumo.

| Token | Valor | Uso |
|---|---|---|
| `wa-cabecalho` | `#008069` | Barra do contato e botão de enviar |
| `wa-fundo` | `#EFEAE2` | Fundo da conversa |
| `wa-saida` | `#D9FDD3` | Balão de quem envia. Na tela cheia, a tela é da empresa: o verde é o agente de IA |
| `wa-entrada` | `#FFFFFF` | Balão recebido (na tela cheia, o cliente), painéis, avatar e campo de mensagem |
| `wa-texto` | `#111B21` | Texto dos balões |
| `wa-meta` | `#667781` | Horário e aviso de data |
| `wa-check` | `#53BDEB` | Confirmação de leitura |

Regras:

- Nomes, pedidos e números das conversas são ilustrativos e o bloco leva a nota "Conversas ilustrativas".
- O logo do WhatsApp não aparece; a interface é reproduzida só para o visitante reconhecer o canal.
- A tela fica num card dark (`ink-925` → `ink-950`, sem contorno, `radius-panel`, padding 40px) junto com o título da seção e o seletor "WhatsApp · CRM" [v0.8.6, E41]. O degradê ciano do card antigo saiu.
- A conversa roda em loop: "digitando…" no cabeçalho antes da mensagem do cliente, a resposta do agente digitada no campo, tiques cinza que ficam azuis e o selo de não lida antes de abrir a próxima conversa. Pausa fora da tela; com movimento reduzido, a primeira conversa aparece pronta.

### 2.11 Interface do RD Station CRM na demonstração [v0.8.6]

Na mesma demonstração da página de IA, depois da conversa de vendas, a tela passa para o funil de negociações do RD Station CRM (hoje RD Vendas), integração confirmada pelo usuário em 2026-11-24 e registrada em `rumo-cowork/knowledge/rumo.md` (5.4). Um cursor com a etiqueta "Agente de IA" (seta `brand`, etiqueta `ink-950`, no padrão dos cursores da M19) cria a negociação, preenche os campos, arrasta o card de "Sem contato" para "Apresentação" e cria a tarefa da reunião (E41). Cores lidas das telas que a própria RD Station publica; valem só dentro da tela (`.rdc`).

| Token | Valor | Uso |
|---|---|---|
| `rd-primaria` | `#16C7D1` | Botão Criar, Salvar, aba ativa, filtro, etiqueta "Em andamento" |
| `rd-fundo` | `#FBFCFC` | Fundo da tela |
| `rd-superficie` | `#FFFFFF` | Barra do topo, cards, painel lateral |
| `rd-coluna` | `#EDEFF2` | Fundo das colunas do funil |
| `rd-controle` | `#E2E5E9` | Contornos, botão "Criar tarefa", total da coluna |
| `rd-nova` | `#4C6CBB` | Etiqueta "Nova" e avatar do usuário |
| `rd-texto` | `#212429` | Textos e aviso de tarefa criada |
| `rd-meta` | `#636E7C` | Textos secundários e ícones |

Regras:

- O logo da RD Station não aparece; a interface é reproduzida só para o visitante reconhecer o CRM.
- Negociações, empresas e valores são ilustrativos, cobertos pela nota "Conversas e dados ilustrativos".
- Em telas estreitas, só as colunas "Sem contato" e "Apresentação" aparecem.

### 2.12 Demonstrações interativas e selos de segmentos (Softwares e Aplicativos) [v0.8.10]

**Também na Home [v0.8.12]:** a paleta `dm-*` vale ainda para os balões de serviço da rede do hero da Home (aplicativos em `dm-rose` e suporte em `dm-amber`, E48). **[v0.8.24]** Na Home publicada, vale também para os emblemas dos 16 perfis profissionais da faixa abaixo do hero e para os ícones dos cards de Serviços (E50); a faixa de pixels em gravata do hero desta página aparece ainda atrás do card "Quem somos" (E59).

Na página `servicos/softwares-e-aplicativos/index.html`, o slider de segmentos atendidos (12 setores com emblemas coloridos no padrão da faixa da página de IA) e os três cards animados da seção "Na prática" (Aplicativos, Integração e Sustentação, com wireframes SaaS clean em branco/cinza e interfaces de sistemas/aplicativos em código) usam os tokens dedicados `dm-*` (E45). Valem apenas dentro dos containers de demonstração (`.dm3`) e nos ícones de segmento (`.hx-segs`).

| Token | Valor | Uso |
|---|---|---|
| `dm-surface` | `#F8FAFC` | Superfície clara dos wireframes SaaS clean e cabeçalhos internos |
| `dm-surface-alt` | `#EEF2F6` | Colunas de funil, seleções suaves e fundos secundários nos wireframes |
| `dm-border` | `#E2E8F0` | Contornos, divisórias e trilhas de barra de progresso nos mockups |
| `dm-line` | `#CBD5E1` | Traços tracejados, barras de gráfico e placeholders de wireframe |
| `dm-muted` | `#64748B` | Rótulos secundários, metadados e ícones discretos nos mockups |
| `dm-ink` | `#1E293B` | Texto principal e controles escuros dentro dos wireframes |
| `dm-ink-strong` | `#0F172A` | Títulos, valores de destaque e moldura escura nos mockups |
| `dm-blue` | `#0A77D6` | Destaque de aplicativos iOS/App Store, telemedicina e segmentos |
| `dm-blue-soft` | `#DBEAFE` | Fundo suave de especialidade clínica, prévias e ícones |
| `dm-indigo` | `#6366F1` | Acento complementar em cards de app e selo de Educação |
| `dm-teal` | `#14B8A6` | Ícone do app de telemedicina e selo de Seguros |
| `dm-green` | `#10B981` | Confirmação de venda, estabilidade operacional e selos de Saúde/Agro |
| `dm-green-soft` | `#DCFCE7` | Fundo de confirmação, ganho no CRM e variação positiva |
| `dm-purple` | `#820AD1` | Interface bancária (estilo Nubank) e selo Imobiliário |
| `dm-purple-soft` | `#F3E8FF` | Ações rápidas e destaque de conta na interface bancária |
| `dm-rose` | `#E11D48` | Alertas de falha, erros de processamento e selo Automotivo |
| `dm-rose-soft` | `#FFE4E6` | Fundo suave de alerta de erro e especialidade de Cardiologia |
| `dm-amber` | `#F59E0B` | Estado de processamento, avaliações e selos de Advocacia/Varejo/Indústria |
| `dm-amber-soft` | `#FEF3C7` | Fundo suave de estado em andamento e detalhes de ícones |

## 3. Tipografia

### 3.1 Família: Inter [EVOLUÇÃO v0.8.27]

**Decisão do usuário (v0.8.27):** o site usa **Inter**, a família do site Starks (referência do hero da página de Infraestrutura), em títulos, corpo e interface, com **Geist Mono** nos rótulos e na camada técnica (E63). A Inter tem desenho mais aberto e leitura mais neutra que a Geist e mantém os mesmos pesos, a mesma escala (3.3) e o mesmo espaçamento dos títulos.

**Histórico (v0.4 a v0.8.26):** o site usava **Geist**, a família da referência Lumora, em títulos, corpo e interface, com **Geist Mono** nos rótulos e na camada técnica. Substitui a Satoshi: a Geist é mais encorpada, tem mais leitura e combina com a mono da mesma família. Poppins e Satoshi ficam fora do site.

- Uma família (com sua mono) mantém consistência e carregamento leve.
- Contraste entre níveis vem de **tamanho e peso**, não de troca de família.
- **Geist Mono:** labels de seção, rótulos HUD, índices (`01 / 05`), metadados e números de painel. Caixa alta quando for rótulo, até 13px (exceto números de painel do HUD).
- **Fallback:** `system-ui`.

**Carregamento:** Google Fonts (Inter e Geist Mono, licença SIL Open Font License), variável, `display: swap`, pré-carregar só Inter. Números tabulares (`tnum`) em contadores e tabelas.

### 3.2 Pesos [EVOLUÇÃO v0.4]

| Uso | Peso |
|---|---|
| Display, H1, H2, H3 | **500 (Medium)** [v0.8.11], como nos títulos da página Softwares e Aplicativos (E46). Até a v0.8.10 era 600 (SemiBold), como na Lumora |
| H4, botões, números grandes | 500 (Medium) |
| Lead, corpo, interface, navegação | 400 (Regular) |
| Números do HUD | Geist Mono 400 |
| Números da lista de Desafios [v0.8.24] | **300 (Light)**, só no `.ds-n` da Home (E60), em `text-h2` e `fg-subtle`. Fora dele, o site não usa 300 |
| 600 (SemiBold) [v0.8.75] | Só em detalhes de interface: links do menu do celular (28 px), negrito do aviso do WhatsApp, iniciais dos avatares e o itálico do card "Quem somos". Nunca em títulos de seção ou de card (ver P16) |
| 700 ou mais | Não usar. Exceção: dentro de telas ilustrativas (mockups), que seguem a interface que imitam |
| Itálico [v0.8.14] | Só na 2ª linha do título do card "Quem somos" ("*Rumo*"), em Inter itálico 600 (Geist até a v0.8.26), carregado à parte (E49). Fora dele, o site não usa itálico |

No máximo 3 pesos por tela.

### 3.3 Escala fluida [v0.4]

Escala harmônica: o display tem cerca de **4x o lead** (Lumora: 68px sobre 18px). Valores de 375px a 1440px.

| Token | Tamanho | Desktop / mobile | Entrelinha | Tracking | Peso | Uso |
|---|---|---|---|---|---|---|
| `display` | `clamp(2.75rem, 5.6vw, 5rem)` | 80 / 44 | 1.02 | -0.04em | 500 [v0.8.11] | Título do hero. Uma vez por página |
| `h1` | `clamp(2.5rem, 4.4vw, 4rem)` | 64 / 40 | 1.04 | -0.04em [v0.8.11] | 500 [v0.8.11] | Título de página interna, CTA final |
| `hero-wide` [v0.8.9] | `clamp(2.25rem, 4.1vw, 3.75rem)` | 60 / 36 | 1.04 | -0.04em [v0.8.11] | 500 [v0.8.11] | Título de hero em duas linhas largas, a primeira terminando no fim do bloco de texto ao lado, como no Sluice (Softwares e Aplicativos, E44) |
| `h2` | `clamp(2rem, 3.4vw, 3rem)` | 48 / 32 | 1.08 | -0.04em [v0.8.11] | 500 [v0.8.11] | Título de seção, manifesto |
| `h3` | `clamp(1.375rem, 2vw, 1.75rem)` | 28 / 22 | 1.2 | -0.02em | 500 [v0.8.11] | Título de bloco, card grande |
| `h4` | `clamp(1.125rem, 1.4vw, 1.25rem)` | 20 / 18 | 1.3 | -0.01em | 500 | Título de card |
| `stat` | `clamp(2.75rem, 5vw, 4.5rem)` | 72 / 44 | 1 | -0.03em | 500 | Números protagonistas |
| `lead` | `clamp(1.125rem, 1.4vw, 1.25rem)` | 20 / 18 | 1.55 | -0.005em | 400 | Parágrafo abaixo do título |
| `body` | `clamp(1rem, 0.95rem + 0.2vw, 1.0625rem)` | 17 / 16 | 1.6 | 0 | 400 | Texto corrido |
| `body-article` | `clamp(1.0625rem, 1rem + 0.3vw, 1.1875rem)` | 19 / 17 | 1.7 | 0 | 400 | Corpo de artigo e case |
| `small` | `0.875rem` | 14 | 1.55 | 0 | 400 | Descrição de card, apoio |
| `caption` | `0.8125rem` | 13 | 1.5 | 0 | 400 | Legenda, data |
| `label` | `0.75rem` | 12 / 11 | 1 | 0.06em | Mono 500 | Eyebrow de seção (Geist Mono). CAIXA ALTA |
| `button` | `0.9375rem` | 15 | 1 | -0.005em | 500 | Texto de botão |
| `mono-micro` | `0.75rem` | 12 | 1 | 0.06em | Mono 400 | Camada HUD. CAIXA ALTA. Era 11px até a v0.8.74 (E112): nenhum texto do site fica abaixo de 12px |

**Título do hero por tipo de página [v0.8.75, E113].** Medido no site publicado (1440 px):

| Token | No ar | Páginas |
|---|---|---|
| `display` | 80 px | Contato e 404: texto curto, sem foto |
| `hero-wide` | 60 px | Home, Terceirização, Softwares e Aplicativos, Política de Qualidade: título em duas linhas largas |
| `h1` | 64 px (63 px em 1440) | Inteligência Artificial, Política de Privacidade, lista do Blog e artigo |
| `h2` | 48 px | Hero com foto ao lado ou ao fundo: Infraestrutura, páginas de produto e Sobre (pedido do usuário em 2026-11-27: com foto ao lado, título, lead e botões menores) |

Fora do hero, todo título de seção usa `h2` (48 px). Cards grandes usam `h3` (28 px) e cards comuns `h4` (20 px). A pergunta do FAQ (S13) fica em `body` (17 px) peso 400, com a resposta em `body` `fg-muted`.

[EVOLUÇÃO] Corpo mínimo de **16px** (o manual aceitava 0.9rem, cerca de 14px). 16px é o mínimo confortável em tela e evita zoom automático em campos no iOS.

### 3.4 Regras de composição tipográfica

- Contraste de tamanho agressivo: o título tem pelo menos 3x o tamanho do corpo (manual 4.3).
- **Título em degradê e azul** [v0.8.17, EVOLUÇÃO E52, substitui os dois tons da E17]: display, H1 e H2 levam o texto em `heading-gradient` (degradê radial na diagonal, do branco ao cinza `ink-500`) e o trecho mais importante, uma palavra ou uma frase por título, em `brand-text` sólido. O degradê é calculado na caixa do próprio título: `width: fit-content; max-width: 100%; color: transparent; background: var(--heading-gradient); background-clip: text`, e o trecho em azul repete a cor em `-webkit-text-fill-color`. Motivo: textos e títulos no mesmo branco deixavam a página sem hierarquia. Quando o título tem duas frases, o azul fica na que carrega a ideia e a quebra de linha separa as duas (ex.: "Tradição no setor / **financeiro privado.**"). Em superfície clara, o título fica sólido em `fg`, sem degradê e sem azul (ex.: card Quem somos, E49). H3 e H4 ficam em um tom, `fg`. **Exceção [v0.8.13]:** no título do hero da Home, a 1ª frase ("Seu time de TI,") fica em `brand-text` e a 2ª em `fg`, Na seção de serviços da S19, "Uma parceira para a operação inteira." também fica em `brand-text`, por pedido do usuário (E48).
- Títulos com `text-wrap: balance`. Parágrafos com `text-wrap: pretty`.
- Linha de texto corrido com no máximo **65 caracteres** (`max-width: 65ch`). Lead com no máximo 48ch.
- Alinhamento à esquerda por padrão. Centralizar só hero curto, CTA final e manifesto.
- Números com `font-variant-numeric: tabular-nums` em contadores, tabelas e métricas.
- Caixa alta só em `label` e `mono-micro`. Nunca em corpo nem em título.
- Sem texto em contorno, sem sombra em texto, sem degradê dentro de letras, exceto o `heading-gradient` dos títulos (regra acima) e as letras prateadas da S19 (E31).

### 3.5 Hierarquia padrão de uma seção

```
[top headline] • SERVIÇOS               → bolinha brand + Geist Mono 12px, +0.06em, fg-muted (10.3)
[h2]      Sua operação não pode parar.  → heading-gradient
          A nossa também não.           → brand-text (trecho principal)
[lead]    Texto de apoio curto...       → ink-400, máx. 48ch
[ação]    Botão primário ou link        → no máximo um CTA primário
```

Espaços: label → título 24px · título → lead 24px a 32px · lead → ação 40px.

---

## 4. Layout, grid e espaçamento

### 4.1 Breakpoints

| Token | Largura mínima | Colunas | Uso típico |
|---|---|---|---|
| (base) | 0 | 4 | Celular |
| `sm` | 640px | 4 | Celular grande |
| `md` | 768px | 8 | Tablet |
| `lg` | 1024px | 12 | Notebook |
| `xl` | 1280px | 12 | Desktop |
| `2xl` | 1536px | 12 | Desktop grande |
| `3xl` | 1720px | 12 | Container máximo do manual (6.2). O site para em 1440px (4.2) e só centraliza acima disso |

### 4.2 Grid

| Item | Valor |
|---|---|
| Container máximo [v0.8.75] | **1440px** (`container-max`, classe `.wrap` em todas as páginas). O manual previa 1720px; o site publicado usa 1440 |
| Margem lateral [v0.8.75] | `clamp(1rem, 5.5vw, 5rem)` (`page-margin`): 16px no celular, 80px a partir de 1455px, ou a área segura do aparelho (`env(safe-area-inset-*)`), o que for maior. O manual previa `clamp(1.5rem, 3.5vw, 4rem)` |
| Gutter | `clamp(1rem, 1.6vw, 1.5rem)` |
| Coluna de leitura (artigo, case) | Desde a v0.8.67 (E105), o texto do artigo ocupa a largura do grid, com o índice recolhível no topo (12.6). A coluna de 720px fica para textos legais e cases |
| Coluna de texto em seção | 5 a 6 colunas de 12 |

Composições preferidas:

- **5 + 7:** texto à esquerda, visual à direita (padrão de seção);
- **4 + 8:** título curto, visual protagonista;
- **12:** manifesto, número protagonista, CTA final;
- **Bento:** grid de 12 colunas com células de tamanhos diferentes (6+6, 8+4, 4+4+4 em linhas alternadas). Nunca células todas iguais.

Todo canto da composição precisa ter função (reprovação: "espaço vazio no topo direito"). Espaço negativo é intencional; vazio por esquecimento não.

### 4.3 Escala de espaçamento

Base de 4px.

| Token | Valor | Uso típico |
|---|---|---|
| `1` | 4px | Ícone ↔ texto pequeno |
| `2` | 8px | Ícone ↔ texto, gaps de tag |
| `3` | 12px | Padding de tag |
| `4` | 16px | Gap entre elementos de um card |
| `6` | 24px | Label → título, título → lead |
| `8` | 32px | Padding de card |
| `10` | 40px | Lead → CTA |
| `12` | 48px | Padding de card grande |
| `16` | 64px | Cabeçalho de seção → conteúdo |
| `24` | 96px | Cabeçalho de seção → conteúdo (desktop) |
| `32` | 128px | Respiro entre blocos de uma seção longa |

### 4.4 Ritmo vertical das seções

| Token | Valor | Uso |
|---|---|---|
| `section-y` | `clamp(6rem, 11vw, 10rem)` | Padding vertical padrão de seção (96px a 160px) |
| `section-y-tight` | `clamp(4rem, 8vw, 8rem)` | Faixas de prova, logos, seções curtas |
| `section-y-hero` | altura mínima `100svh`, conteúdo ancorado no terço inferior | Hero |

"Na dúvida, dobre o espaçamento" (manual 6.1).

### 4.5 Camadas (z-index)

| Token | Valor | Uso |
|---|---|---|
| `z-base` | 0 | Conteúdo |
| `z-decor` | 1 | Dot grid, mapa de rede, HUD (sempre `pointer-events: none`) |
| `z-raised` | 10 | Cards em hover, mídia sobreposta |
| `z-sticky` | 100 | Elementos sticky de seção |
| `z-nav` | 200 | Navegação |
| `z-overlay` | 300 | Menu mobile, modal |
| `z-modal` | 400 | Modais |
| `z-toast` | 500 | Notificações |
| `z-grain` | 900 | Camada de grão (`pointer-events: none`) |

### 4.6 Diagramação das páginas publicadas [v0.8.75, E113]

Composições que se repetem no site no ar. Use-as como repertório e alterne entre elas: duas seções seguidas com a mesma blocagem (título à esquerda e texto à direita, em paralelo) parecem cópia, e uma seção nova não copia a composição inteira de uma seção da Home (pedidos do usuário, E68 e E69).

| Composição | Como é | Onde está |
|---|---|---|
| Cabeçalho lado a lado | Título `h2` nas colunas 1 a 7 e texto nas 9 a 12, alinhados pela base | Desafios da Home, Serviços prestados dos produtos, perguntas frequentes |
| Cabeçalho centrado | Top headline, título e texto centrados, conteúdo abaixo | Sobre o projeto (produtos), capa da Sobre, card final |
| Lista em linhas | Linhas de largura total separadas por fio: número, título, texto e ação | Desafios da Home, Desafio dos produtos (com foto P&B à esquerda) |
| Grade de cards | 3 × 2 ou 3 × 1 no `gutter`, cards de altura igual | Serviços da Home, diferenciais da Terceirização |
| Bento | Células de tamanhos diferentes, a maior com visual próprio | Hero da Terceirização |
| Tela com card | Tela real numa moldura de navegador clara, com um card de texto avançando sobre ela e alternando os lados | A solução, nos produtos |
| Foto e números | Título, texto e foto de um lado; números grandes com contagem do outro | Resultados dos produtos |
| Mosaico | Fotos de proporções diferentes, com faixa de logos ou texto ao lado | Tradição no setor financeiro (Home), Ações internas (Sobre) |
| Faixa que corre | Logos, perfis ou segmentos em loop horizontal, com as pontas esmaecendo | Perfis abaixo do hero (Home), clientes (Terceirização), segmentos (Sobre) |
| Card final | Painel de 24px com a ampulheta de pixels e a grade de pontos, top headline, título, texto, botão primário e link | Fim de quase todas as páginas (S14) |

Todo bloco fica dentro do `.wrap`. Fotos de fundo do hero e faixas que correm podem sangrar até a borda da tela; o texto delas, não.

---

## 5. Forma: raios, bordas e profundidade

### 5.1 Raios [EVOLUÇÃO: escala explícita dentro da faixa 6px a 12px do manual]

| Token | Valor | Uso |
|---|---|---|
| `radius-xs` | 4px | Checkbox, código inline, marcadores |
| `radius-sm` | 6px | Input pequeno, tooltip, peças pequenas das telas ilustrativas |
| `radius-md` | 8px | Input, container de ícone quadrado, miniaturas |
| `radius-lg` | 12px | **Padrão de card e de foto em card**, mídia, mockup, bloco da faixa de tecnologias |
| `radius-xl` [v0.8.48] | 16px | Fotos e cards das páginas claras institucionais: Sobre (E86) e Contato (E109) |
| `radius-2xl` [v0.8.48] | 20px | Cards da Sobre, foto do time no Contato, capas e painel do Blog (E106) |
| `radius-panel` | 24px | [v0.8.75] **Painéis grandes:** card final (S14), foto do hero das páginas de produto, foto do NOC na Infraestrutura, capa do artigo, cards de produto da Home e da Sobre. Desde a v0.5 não há painel claro subindo sobre a seção escura |
| `radius-pill` | 999px | Botões [v0.8, E34], tag, filtro, status |
| `50%` | círculo | Discos de ícone, avatares, botão da seta, balão do WhatsApp |

[v0.8.75] Cards de conteúdo ficam em 12px; painéis de largura grande, em 24px; 16 e 20px só nas páginas claras institucionais. Nada de canto totalmente reto em botão, card ou foto em card. Fotos de fundo de hero não têm raio; as duas fotos do GPTW na Política de Qualidade também ficam retas, na composição do site antigo (E77).

### 5.2 Bordas

- Sempre **1px**. Nunca bordas grossas (manual 15.3).
- Escuro: `border` (`#262626`) ou branco a 6% a 9%. Hover: `border-strong` (`#2E2E2E`) ou branco a 16%.
- Claro: `ice-200`; hover `ice-300`.
- Destaque: fio ciano que esmaece (degradê 100% → 0%), nunca borda ciano cheia em volta de card.

### 5.3 Profundidade no escuro

No dark, profundidade vem de **tom de superfície + borda + luz de topo**, não de sombra.

| Nível | Especificação |
|---|---|
| 0 · Fundo | `bg` com degradê radial e grão |
| 1 · Superfície | `surface` (`#171717`) + borda `#262626` |
| 2 · Elevada | `surface-raised` (`#1E1E1E`) + borda `#2E2E2E` + `inset 0 1px 0 rgba(255,255,255,.04)` (luz de topo) |
| 3 · Flutuante | Nível 2 + `0 24px 48px -12px rgba(0,0,0,.6)` (modal, dropdown) |

### 5.4 Profundidade no claro

| Token | Valor |
|---|---|
| `shadow-sm` | `0 1px 2px rgba(10,20,25,.06)` |
| `shadow-md` | `0 8px 24px -8px rgba(10,20,25,.12)` |
| `shadow-lg` | `0 24px 48px -16px rgba(10,20,25,.18)` |

Sombras sempre frias (base `#0A1419`), nunca pretas puras. Nada de sombra pesada (manual 15.3).

### 5.5 Vidro (backdrop blur)

Uso **restrito** a dois casos funcionais:

1. navegação depois do scroll;
2. chips flutuando sobre foto ou vídeo.

Especificação escura [v0.8.1]: `background: rgba(5,5,5,.74)`, `backdrop-filter: blur(14px) saturate(140%)`, borda inferior `rgba(255,255,255,.06)`.

Não usar vidro em cards de conteúdo nem em ícones 3D (reprovação: sinais de código em vidro 3D azul).

---

## 6. Iconografia

### 6.1 Biblioteca

**Lucide** (`lucide-react`), estilo outline, conforme manual 9.4.

| Item | Valor |
|---|---|
| Traço | 1.5px (`strokeWidth={1.5}`), sem escalonar o traço com o tamanho (`absoluteStrokeWidth`) |
| Tamanhos | 16px (inline, botões) · 20px (navegação, listas) · 24px (cards) · 32px (destaque de seção) |
| Cor padrão | `fg-muted` |
| Cor de destaque | `brand-text` ou `accent` |
| Cantos | Arredondados (padrão Lucide) |

### 6.2 Regras

- Um estilo só no site inteiro. Não misturar Lucide com Phosphor, Heroicons ou ícones filled.
- Ícone é **apoio**, nunca o protagonista de uma seção.
- **Proibido** o padrão "ícone centralizado em célula igual" repetido em grade (reprovação "desenho de criança"). Em grid de serviços, o ícone fica alinhado à esquerda, pequeno, acima do título, e pelo menos uma célula do grid tem visual próprio (mockup, foto, rota).
- Container de ícone, quando necessário: 40px × 40px, `radius-md`, borda `border`, fundo transparente ou `surface`. Nunca fundo ciano cheio.
- Ícones de tecnologia (stack, integrações): logos oficiais das tecnologias em monocromático `ink-500`, que vão para branco no hover. Nunca em cor original misturada.
- Seta de link: `ArrowRight` ou `ArrowUpRight` (link externo), 16px.

### 6.3 Ícones proprietários (opcional, fase 2)

Para os seis serviços, pode existir um conjunto próprio desenhado sobre o grid da Lucide (24px, traço 1.5px, cantos 2px), incorporando o motivo de rota (linha + nó). Só criar se o conjunto Lucide não diferenciar o site o suficiente.

---

## 7. Imagem: fotografia, 3D, IA e mockups

### 7.1 Hierarquia de imagens

1. **Fotografia real** da Rumo (equipe, sede, eventos, Rumo Academy, NOC);
2. **mockups reais** dos produtos e de entregas;
3. **banco de imagens** [v0.8.75] (Magnific), escolhido pela identidade escura e azul do site, onde ainda não há foto real: serviços, produtos e Home. Desde a v0.8.32 (E68), por pedido do usuário. Pessoas do banco nunca são apresentadas como colaboradores ou clientes da Rumo;
4. **composições gráficas** (tipografia + mapa de rede + HUD + 3D);
5. **imagens geradas por IA**, somente conceituais.

### 7.2 Fotografia

**Tratamento (dark):**

- baixa saturação (–20 a –35);
- contraste alto, pretos levemente levantados (curva com ponto preto em cerca de 8 a 12);
- temperatura neutra a fria; luz ciano só quando vier de fonte real (monitor, luminária);
- vinheta suave e grão por cima, alinhado ao grão do site;
- [v0.8.75] três formas de pôr a foto na página, como está no ar (0.1):
  - **foto em card (padrão):** caixa com `radius-lg` (`radius-panel` em painéis grandes), `object-fit: cover`, sem fade, sem contorno e sem sombra no preto;
  - **foto de fundo do hero:** cobre o hero inteiro, por trás do menu, com véu preto da esquerda e da base, e o texto embaixo à esquerda (Home, Infraestrutura, Política de Qualidade);
  - **mosaico:** fotos de proporções diferentes lado a lado, todas em card (Tradição na Home, Ações internas e Rumo em Movimento na Sobre).
  O fade radial (8.7) fica para mídia solta no preto, fora de card;
- leve dessaturação no navegador (`filter: saturate(.8) contrast(1.04)`) quando a foto de banco destoa das vizinhas, como no mosaico da Home; nunca filtro colorido;
- texto sobre foto: overlay `#050505` de 40% a 70% (manual 10.2). **Exceção [v0.8]:** nas imagens dos cards de serviço da S19, o degradê vai de 0% no topo a 97% na base, por pedido do usuário (E35).

**Tratamento (seções claras):** natural, levemente dessaturado, sem overlay escuro, cantos `radius-lg` (16 a 20px na Sobre e no Contato).

**Logos de clientes [v0.8.75]:** no preto, brancos monocromáticos (`filter: brightness(0) invert(1)`), com a mesma altura óptica, em faixa que corre; coloridos só na Política de Qualidade (E79). Só clientes autorizados (base, seção 16).

**Arquivos:** as fotos ficam por página em `assets/<página>/` (por exemplo `assets/home/`, `assets/infraestrutura/`, `assets/sobre/`), em WebP com versões para o celular (E112).

**Lista de fotos reais para produzir [PENDENTE]** (onde hoje há banco de imagens):

| Tema | Enquadramento |
|---|---|
| Desenvolvimento | Pessoas trabalhando com código em telas, luz do monitor no rosto, sem olhar para a câmera |
| Sustentação 24/7 | Telas de monitoramento e painéis reais, ambiente de baixa luz |
| Squads | Conversas reais em torno de tela ou quadro, plano médio, em ação |
| Rumo Academy | Treinamentos, mentoria, mãos em teclado |
| Sede | Fachada, arquitetura, detalhes de materiais (Lagoa Santa) |
| Liderança | Retratos ambientados, luz lateral, fundo escuro, sem pose de banco de imagem |
| Eventos | Minas Summit e eventos com presença real da Rumo |
| Detalhes | Hardware, cabos, teclados, close-ups técnicos para composições |

Evitar: aperto de mão, sorriso posado para a câmera, reunião encenada, foto clara e saturada sem tratamento (manual 10.5 e 15.4). **Exceção [v0.8.23]:** no card do DataCar da nova Home, a peça do produto traz uma modelo sorrindo para a câmera, em foto saturada e sem o tratamento dark, fora da hierarquia da 7.1 (não é foto da Rumo), por decisão do usuário (E58).

**Histórico [v0.8.28 a v0.8.30]:** a página de Infraestrutura e Cibersegurança usou uma foto de banco de imagem escolhida pelo usuário (profissional com tablet num data center): num retângulo abaixo do hero (E64), no fundo do hero (E65, recusada) e num card sobre a faixa de pixels (E66). Na v0.8.31 (E67), o card mostrou o painel dos serviços e a foto saiu do site. **Exceção [v0.8.32]:** a página refeita (E68) usa quatro fotos reais do banco de imagens Magnific, escolhidas pelo usuário por terem a identidade escura e azul do site: o suporte com headset no hero, a dupla no centro de dados na seção de monitoramento, o especialista com prancheta entre os servidores na cibersegurança e o switch com fibra óptica nos serviços. Por pedido do usuário, o banco de imagens entra no lugar da foto real da Rumo (7.1) até que o NOC seja fotografado; pessoas sem olhar para a câmera, em ação, sem pose.

**Exceção [v0.8.8]:** no hero da página Softwares e Aplicativos, um colaborador real da Rumo, com autorização de uso da imagem, olha para a câmera diante de um monitor com código (`assets/softwares/hero.webp`), por decisão do usuário (E43). A foto ocupa o hero inteiro, ancorada embaixo e à direita, com a pessoa à direita, e se dissolve no preto à esquerda e na base; o texto fica nas colunas 1 a 6, sobre um véu `#050505` de até 70% que clareia em direção à foto. Sob o cursor, a foto revela código (máscara radial). Vale só para retratos reais e autorizados; pessoas geradas por IA seguem proibidas como colaboradores (7.4).

### 7.3 3D

| Regra | Especificação |
|---|---|
| Materiais | Monocromáticos: grafite, preto fosco, metal escovado escuro, vidro fumê escuro |
| Cor | O ciano entra como **luz** (emissivo pequeno, reflexo, linha de rota), nunca como material dominante |
| Iluminação | Low-key, luz de recorte lateral, sombra projetada de verdade |
| Objetos aprovados | Símbolo da Rumo extrudado monocromático (capa isométrica aprovada). O globo saiu na v0.4 |
| Proibido | Glow ou contorno no símbolo; blobs coloridos; robôs humanoides; esferas cromadas sem conceito; 3D "fofo" |
| Entrega | Tempo real (React Three Fiber) no hero; renders estáticos ou vídeo `webm` nas demais seções. **Exceção [v0.8]:** o símbolo em vidro da S19 roda em tempo real (Three.js), carregado só perto da seção, com resolução de no máximo 1.5x, pausado fora da tela e trocado pelo símbolo plano no celular (E31) |

### 7.4 Imagens geradas por IA

- Somente conceituais: ambientes, texturas, materiais, abstrações de dados.
- Pessoas geradas por IA nunca representam colaboradores, clientes ou depoimentos da Rumo. **Exceção [v0.8.22]:** a peça do SGAE na nova Home traz um leiturista em ilustração 3D, personagem do produto e não colaborador, por decisão do usuário (E57).
- Mesmo tratamento da fotografia real.
- Nunca simular evento, escritório ou entrega que não aconteceu.

### 7.5 Mockups

- Telas reais dos produtos e de projetos entregues (com autorização do cliente).
- Interface dark ou clara conforme o produto real. Não "escurecer" a interface de um produto que é claro.
- Moldura mínima: `radius-lg`, borda `border`, sombra nível 3. Sem moldura de notebook 3D genérica. **Exceção [v0.8.22]:** a peça do SGAE na nova Home mostra o app num celular 3D inclinado, como veio do produto (E57).
- Proibido inventar funcionalidade ou exibir dado fictício como real (manual 10.7).

### 7.6 Composições tipográficas

Seções sem foto se apoiam em tipografia + camada técnica:

- display gigante com revelação por linha e título em degradê e azul (3.4);
- número protagonista (`stat`) com rota desenhada até ele;
- manifesto em uma coluna, com HUD discreto nos cantos.

### 7.7 Proporções de mídia

| Uso | Proporção |
|---|---|
| Hero com foto de fundo [v0.8.75] | Largura da tela e altura do hero (de 1,6:1 a 2:1 em 1440), `object-fit: cover`, com véu |
| Foto do hero das páginas de produto [v0.8.75] | 6:5 |
| Card de produto (Home, Softwares, Sobre) [v0.8.75] | 12:7 |
| Card de serviço com foto (Softwares) [v0.8.75] | 8:9 |
| Linha do Desafio (produtos) [v0.8.75] | 8:3, em P&B |
| Tela do sistema (produtos) | Proporção real da tela, em geral 16:9 |
| Foto de Resultados (produtos) [v0.8.75] | 4:5 |
| Capa de artigo | 16:9 (14:9 na lista do Blog) |
| Mosaico [v0.8.75] | Proporções misturadas, de 0,7 a 1,9 |
| Card de case | 16:10 |
| Retrato de liderança | 4:5 |
| Thumbnail de vídeo | 16:9 |

---

## 8. Efeitos e texturas

Cada efeito tem função. Nenhum entra só para "parecer tecnologia" (manual, `CLAUDE.md` seção 19). Máximo de **dois efeitos da camada técnica visíveis por viewport** (o grão não conta).

### 8.1 Grão (obrigatório)

Toda superfície do site tem grão, como em todas as peças aprovadas.

| Item | Valor |
|---|---|
| Implementação | Uma única camada fixa em tela cheia, com ruído SVG (`feTurbulence`, `baseFrequency` cerca de 0.8) ou PNG de ruído 256px repetido |
| Opacidade [v0.8.75] | **6%** na camada de grão, no preto e no claro, como em todas as páginas no ar (`grain-opacity`). Até a v0.8.74 o guia pedia 3,5% a 5% no escuro e 2,5% no claro |
| Mistura [v0.8.75] | `mix-blend-mode: overlay` nas duas superfícies (`grain-blend`). As linhas (8.1b) usam a cor `fg` da superfície, escuras no claro |
| Camada | Uma só por página, `position: fixed`, acima do conteúdo e abaixo do menu (`z-index` 200), com o grão e as linhas juntos (`.texture .grain` e `.texture .lines`); o verificador recusa página sem as duas |
| Interação | `pointer-events: none`, `z-grain` |
| Movimento [v0.5] | Grão em movimento: a camada (80px maior que a tela) desloca até 24px em 7 passos a cada 1,4s (`steps(7)`), só com `transform`. Parado em movimento reduzido |

### 8.1b Linhas de varredura [v0.5]

Textura de linhas horizontais finas sobre toda a página, junto com o grão. Princípio aprendido no site de referência Signal (Framer), aplicado com valores próprios.

| Item | Valor |
|---|---|
| Desenho | Linha de 1px a cada 3px: `repeating-linear-gradient(180deg, rgb(231 233 234) 0 1px, transparent 1px 3px)` |
| Opacidade | 2,5% a 3% |
| Camada | Fixa, em tela cheia, acima do conteúdo e abaixo da navegação, `pointer-events: none` (mesma camada do grão) |
| No Figma | Componente `Texture/Lines` (preenchimento em mosaico) sobre cada seção e template |
| Limite | Nunca mais forte que 4%: a linha é percebida como acabamento, não como efeito |

```css
.texture { position: fixed; inset: 0; pointer-events: none; z-index: 200; overflow: hidden; }
.texture .lines { position: absolute; inset: 0; opacity: .028;
  background: repeating-linear-gradient(180deg, rgb(231 233 234) 0 1px, transparent 1px 3px); }
.texture .grain { position: absolute; inset: -80px; opacity: .06; mix-blend-mode: overlay;
  background-image: var(--grain); animation: grain 1.4s steps(7) infinite; }
```

### 8.2 Fundo escuro com profundidade

Degradê radial do topo central `#121212` → `#050505` (seção 2.6) + grão. Nenhuma seção escura tem fundo chapado.

### 8.3 Dot grid

| Item | Valor |
|---|---|
| Ponto | 1px |
| Espaçamento | 24px |
| Cor | Branco a 6% (escuro) · ciano a 10% (claro) |
| Máscara | Sempre com fade radial: aparece em uma área (atrás do título ou do visual), nunca uniforme na página toda |
| Conceito | Dados, redes, sistemas |

### 8.4 Mapa da operação (assinatura, substitui o globo) [v0.4]

O globo em wireframe saiu: ficava vazio, sem impacto e sem interatividade. No lugar, uma rede viva no estilo da referência Signal (componente `BG/Network Graph`).

| Item | Valor |
|---|---|
| Base | Pretos frios: radial `#11141A` → `#0A0C0F` → `#07080A` |
| Grade | Linhas de 1px a cada 60px, branco a 3% |
| Hubs | 12 hubs rotulados em Geist Mono 12px (squad-java, erp-core, noc-24/7, crm, ia-agent, cloud-aws, legado-cobol, api-gateway, db-oracle, devops-k8s, qa, squad-.net): quadrado 12px com miolo |
| Satélites | ~300 nós com glifos técnicos (quadrado, losango, anel, ponto), ligados ao hub por arestas de 1px a 4% a 13%; rótulos curtos a 20% |
| Poeira | ~340 micropontos de 1,2px a 5% a 19% |
| Rotas ativas | 6 arestas em degradê azul quase branco → ciano, com nós acesos (anatomia 8.8) |
| Zona calma | Elipse central onde a rede esmaece até 8%; o texto do hero fica ali |
| Legibilidade | Véu radial `#07080A` (94% → 0) atrás do conteúdo central e véus nos cantos atrás do HUD |
| No site | Canvas 2D: nós flutuam de 6 a 14px, rotas pulsam a cada 4s, raio de 140px atrai nós ao redor do mouse e acende arestas, hover no hub abre um cartão (efeito 05 da seção 8.11) |

Os rótulos são ilustrativos da operação de um cliente (sistemas e squads genéricos), sem números inventados.

### 8.4b Dot grid com spotlight [v0.4]

Componente `BG/Dot Grid Spotlight`: pontos de 1,5px a cada 28px (branco 10%). Num raio de 360px ao redor do cursor os pontos crescem até 3px e clareiam até azul quase branco, e uma luz direcional acompanha o cursor. Bordas esmaecem. Uso: CTA final, diagnóstico, Rumo AI.

### 8.5 Linhas de rota (assinatura)

O motivo visual próprio do site.

| Item | Valor |
|---|---|
| Linha | 1px, `ink-700` (rota inativa) ou fio ciano que esmaece (rota ativa) |
| Nó | 3px a 4px. Nó aceso: miolo quase branco + halo azul claro + halo ciano (seção 8.8), com anel fino a 35% no nó ativo. Nó apagado: `ink-600` |
| Comportamento | Desenha-se com o scroll (`stroke-dashoffset`), ligando etapas, números ou seções |
| Usos | Linha do tempo (1997 até hoje), "como trabalhamos", integração de sistemas, Non-Invasive Deployment, conexão entre serviços |
| Limite | Uma rota por seção |

### 8.6 Camada HUD

Aprovada nas capas pessoais HUD. Sempre 3º nível.

| Elemento | Especificação |
|---|---|
| Cantoneiras | 12px × 12px, traço 1px, branco a 20%, nos cantos do visual protagonista |
| Régua | Ticks de 1px a cada 8px, um maior a cada 64px, branco a 12% |
| Cruz de registro | 9px × 9px, traço 1px, branco a 20% |
| Rótulos técnicos | `mono-micro`, branco a 30% a 38% (ex.: `RUMO.SOLUÇÕES`, `// DESDE 1997`, `01 / 06`, coordenadas reais da sede) |
| Destaque | No máximo um rótulo em ciano por seção |

Rótulos HUD só trazem informação verdadeira. Nada de dados técnicos inventados como "decoração" (nada de `UPTIME 99.99%` se não for dado real).

### 8.7 Fade radial

Máscara radial que dissolve bordas de foto, vídeo, 3D ou mockup no fundo. Padrão para toda mídia em seção escura que não está dentro de um card.

### 8.8 Luz direcional (substitui o "glow ambiente") [v0.3]

Luz não é um círculo ciano com desfoque gaussiano: isso parece uma mancha, não luz (reprovado). Luz nasce de uma **fonte** e cai em gradiente de várias paradas, sempre na mesma direção.

**Anatomia (de cima para baixo):**

| Camada | Cor | Papel |
|---|---|---|
| 1 · Fonte | `light-core` #F2FBFF, 80% a 95% | Fio fino onde a luz bate: borda de topo, aresta, horizonte |
| 2 · Núcleo | `light-near` #7FD8F5 (e `light-ice` #BFEFFF junto à fonte) | Faixa curta e intensa logo abaixo da fonte |
| 3 · Corpo | `rumo-500` #00ACE5, 10% a 25% | A massa de luz que desce |
| 4 · Queda | `light-fall` #005A78 → transparente | Queda longa e não linear |

Regras:

- Camadas sobrepostas em `mix-blend-mode: screen` (ou `plus-lighter`), nunca uma mancha só.
- Direção única no site: do **topo** (cards, painéis, barra de pergunta, seções).
- Grão por cima, para o degradê não formar faixas.
- Proibido: elipse ciano desfocada como efeito principal, luz pulsando, luz sobre logo, símbolo, ícone ou texto.

**Três aplicações (componentes no Figma):**

| Aplicação | Componente | Onde |
|---|---|---|
| Borda de topo | `Light/Top Edge` (Default, Strong) | Card luminoso, card de produto (na cor accent), painel do diagnóstico, card da narrativa sticky, célula maior do bento. Strong = hover |
| Aro (sem uso desde v0.4) | `Light/Rim` | Mantido só como referência da anatomia em aro |
| Controle aceso | Efeitos em camadas | Barra de pergunta, chip ativo, botão primário em hover: borda clara no topo que vira ciano embaixo, realce branco interno de 1px, halo azul claro curto + halo ciano longo |

Nós de rota acesos: miolo quase branco + halo azul claro (5px) + halo ciano (16px), com um anel fino a 35% em vez do círculo ciano chapado.

**Receita CSS da borda de topo:**

```css
.light-top {
  position: absolute; inset: 0 0 auto 0; height: 260px;
  pointer-events: none; mix-blend-mode: screen;
  background:
    linear-gradient(90deg, transparent 4%, rgb(127 216 245 / .4) 25%,
      rgb(242 251 255 / .85) 50%, rgb(127 216 245 / .4) 75%, transparent 96%)
      top / 100% 1px no-repeat,                                  /* 1 · fonte */
    radial-gradient(55% 90% at 50% 0%,
      rgb(191 239 255 / .36) 0%, rgb(127 216 245 / .26) 15%,     /* 2 · núcleo */
      rgb(0 172 229 / .14) 40%,                                  /* 3 · corpo */
      rgb(0 90 120 / .05) 70%, transparent 100%);                /* 4 · queda */
}
```

No site, a borda de topo do card acompanha o cursor no eixo x.

**Spotlight do cursor [v0.5]:** além da luz de topo, todo container interativo (cards de serviço, diferenciais, avaliações, painel do diagnóstico) tem um spotlight que acompanha o cursor por onde ele for, em x e y. São duas camadas, as duas em Screen e com a mesma anatomia de luz:

| Camada | Especificação |
|---|---|
| Spotlight interno | Radial de 440px centrado no cursor: azul quase branco 16% → azul claro 10% (20%) → ciano 5% (42%) → `light-fall` 2% (58%) → transparente (70%) |
| Borda acesa no cursor | Radial de 280px no cursor aplicado só na borda de 1px (máscara): branco-azulado 80% → azul claro 38% → ciano 12% → transparente |
| Movimento | Posição com lerp 0,18 por quadro (segue sem atraso perceptível); aparece e some em `dur-base` |
| Limite | Só desktop (`hover: hover`); nunca em botões, inputs ou listas |

```css
.card .spot { position: absolute; inset: 0; pointer-events: none; mix-blend-mode: screen; opacity: 0;
  background: radial-gradient(440px circle at var(--mx) var(--my),
    rgb(191 239 255 / .16), rgb(127 216 245 / .10) 20%, rgb(0 172 229 / .05) 42%,
    rgb(0 90 120 / .02) 58%, transparent 70%); }
.card:hover .spot { opacity: 1; }
```

### 8.9 Borda acesa (cards)

| Item | Valor |
|---|---|
| Borda | Degradê vertical: azul quase branco no topo (22%; 55% no hover) → azul claro → branco a 7% → 5% embaixo |
| Hover | `Light/Top Edge` passa de Default para Strong, a borda clareia, elevação nível 3 |
| Cursor [v0.5] | Luz de topo segue o x; spotlight interno e borda acesa seguem x e y do cursor (seção 8.8). Só desktop (`@media (hover: hover)`) |
| Limite | Não usar em botões, inputs ou listas |

### 8.10 Ritmo entre seções [v0.5, v0.8.75]

**Como está no ar [v0.8.75]:** Home e páginas de serviço não trocam de superfície e seguem a tabela abaixo. Nas páginas de produto e nas institucionais, o ritmo vem da troca de superfície: preto, branco `ink-0` e cinza `ink-50` em faixas de largura total, sem fio entre elas; o `section-y` é o mesmo nas três. Nas páginas de produto, duas faixas seguidas nunca têm o mesmo tom; na Sobre, seções brancas seguidas se separam só pelo espaço. No Contato, uma linha `border` separa as seções (E109).

**Histórico [v0.5]:** o site não trocava de superfície: tudo acontecia no preto infinito. O painel claro que subia sobre a seção escura foi retirado na v0.5 (decisão do usuário: "distorceu muito a identidade visual").

| Recurso | Especificação |
|---|---|
| Espaço | `section-y` (160px) entre seções |
| Fio | Linha de 1px, branco 8%, que esmaece nas pontas (`transparent → 8% → 8% → transparent`), na largura do conteúdo |
| Densidade | Alternar seções com efeito (mapa, dot grid, luz) e seções calmas (só textura) |

Não usar ondas, diagonais ou formas orgânicas entre seções.

### 8.11 Efeitos interativos padronizados [v0.4]

No Figma: página 05 · Imagem e efeitos, prancha "Efeitos interativos" (quadros de estado de cada efeito).

| # | Efeito | Quando | Parâmetros | Implementação | Movimento reduzido |
|---|---|---|---|---|---|
| 01 | Dot grid com spotlight | Fundos escuros (CTA final, diagnóstico, Rumo AI) | Raio 360px; pontos crescem e clareiam; luz segue o cursor | Canvas 2D ou CSS mask com `--x/--y` no `pointermove`, lerp 0,12 | Spotlight fixo no centro |
| 02 | Spotlight que segue o cursor [v0.5] | Todo container interativo, barra de pergunta | Luz de topo segue o x; spotlight de 440px e borda acesa seguem x e y (seção 8.8) | `pointermove` → CSS vars `--x`, `--mx`, `--my` com lerp (ou Motion `useSpring` 300/40) | Sem spotlight; hover troca a luz de topo para Strong |
| 03 | Borda luminosa que percorre | Um destaque por página | Segmento branco → azul claro → ciano percorre a borda em 6s | `conic-gradient` + `@property --angle` + mask | Borda acesa estática |
| 04 | Spotlight de seção | Heros internos, seções de destaque | Cone de luz do topo, desloca até 120px na direção do cursor | Radial elíptico + `useSpring` | Cone centralizado |
| 05 | Rede de partículas | Hero da Home, Rumo AI | Flutuação 6 a 14px, pulso das rotas a cada 4s, atração em 140px, cartão no hover | Canvas 2D próprio (DPR máx. 1,5, pausa fora da tela) | Quadro estático |
| 06 | Mockup de dashboard | Sustentação, IA, produtos | Dados ilustrativos sinalizados; linhas com stagger 60ms; gráfico desenha em 1,2s | React (Recharts/visx) ou SVG + Motion | Estático completo |
| 07 | Ícones animados (Lottie) | Confirmações, etapas, estados vazios | Traço 1,5px, até 1,2s, toca uma vez | `@lottiefiles/dotlottie-react` a partir dos ícones Lucide | Último quadro |
| 08 | Estados com Framer Motion | Botões, cards, menus, abas, modais | Hover 200ms; layout 400ms ease-out; presence com y 8px; spring sem overshoot | `motion/react`: `whileHover`, `layout`, `AnimatePresence` | Só cor e opacidade |
| 09 | Revelação ao rolar | Toda entrada de bloco | 15% visível, uma vez; y 24 → 0 em 750ms; stagger 60ms | `whileInView` + `viewport {once:true, amount:.15}` | Fade de 200ms |
| 10 | Texto letra por letra | Manifesto e números protagonistas | Opacidade + blur 6px + y 8px por letra, 28ms entre letras, máx. 1,2s | Split por caractere + `staggerChildren`; `aria-label` com o texto | Fade único |
| 11 | Digitação (typewriter) | Barra de pergunta, terminal, replay | 40ms/caractere, cursor 1,1s, pausa 1,8s, apaga a 20ms | Hook `useTypewriter` + `useReducedMotion` | Primeira sugestão fixa |
| 12 | Parallax de profundidade | Hero e seções em camadas | Grade 0,1 · mapa 0,25 · luz 0,4 · conteúdo 1,0; máx. 80px | `useScroll` + `useTransform`; Lenis (lerp 0,1) | Camadas fixas |

Regras de convivência: no máximo dois efeitos ambientes por viewport (o grão não conta); efeitos nunca atrás de texto sem véu de legibilidade; todo efeito pausa fora da tela.

### 8.12 Legibilidade sobre fundos [v0.4]

- Todo texto sobre fundo com efeito (mapa, dot grid, foto) fica sobre um **véu**: radial `#07080A` de 90% a 95% no centro, esmaecendo até 0.
- HUD nos cantos ganha véu próprio.
- Linhas, nós e rótulos do fundo nunca cruzam títulos ou parágrafos: a zona calma do mapa e o véu garantem isso.
- Contraste AA conferido com o fundo **mais claro** que pode passar atrás do texto.

---

## 9. Movimento

Nível escolhido: **rico e imersivo**, com a precisão do manual (sem bounce, sem frenesi). O movimento é o principal tradutor de "velocidade de startup".

### 9.1 Tokens de duração [EVOLUÇÃO: amplia a faixa 0.4s a 0.75s do manual]

| Token | Valor | Uso |
|---|---|---|
| `dur-instant` | 100ms | Pressionar botão |
| `dur-fast` | 200ms | Hover de cor, borda, ícone |
| `dur-base` | 400ms | Abrir acordeão, trocar aba, menus |
| `dur-slow` | 750ms | Revelações de conteúdo |
| `dur-cinematic` | 1200ms | Hero, transição de página, revelação de display |
| `dur-ambient` | 40s a 90s | Loops (flutuação do mapa de rede, marquee) |

### 9.2 Curvas

| Token | Valor | Uso |
|---|---|---|
| `ease-out` | `cubic-bezier(.16,1,.3,1)` | **Padrão** (manual 7). Entradas e revelações |
| `ease-in-out` | `cubic-bezier(.65,0,.35,1)` | Troca de estado, transição de página |
| `ease-in` | `cubic-bezier(.7,0,.84,0)` | Somente saídas |
| `linear` | `linear` | Loops ambientes |

Molas (spring) só sem overshoot (amortecimento crítico), por exemplo em elementos que seguem o mouse.

### 9.3 Coreografia

| Parâmetro | Valor |
|---|---|
| Deslocamento de entrada | 24px (elementos pequenos) · 48px (blocos). Nunca mais de 64px |
| Stagger entre itens | 60ms |
| Stagger entre linhas de título | 80ms |
| Tempo total máximo de uma sequência | 1200ms |
| Gatilho | Quando 15% do elemento entra na tela. Uma vez só (não reanimar ao voltar) |
| Ordem | Sempre a ordem de leitura: label → título → lead → ação → visual |

### 9.4 Catálogo de padrões

| Código | Padrão | Especificação |
|---|---|---|
| **M01** | Entrada de bloco | Opacidade 0 → 1 + `translateY(24px)` → 0, `dur-slow`, `ease-out` |
| **M02** | Título por linha | Cada linha em máscara (`overflow: hidden`), sobe de 100% → 0, 900ms, stagger 80ms (a sequência inteira cabe em 1200ms) |
| **M03** | Manifesto que acende | Parágrafo do manifesto começa em `fg-unlit` (22%) e cada palavra vai a `fg` ligada ao scroll (começa com a seção a 80% da tela, termina a 30%). Uma palavra-chave termina em `brand-text`. Movimento reduzido: texto já aceso |
| **M04** | Contador | Número sobe de 0 ao valor real em 1600ms, `ease-out`, números tabulares. Só números de `rumo-cowork/knowledge/rumo.md` |
| **M05** | Rota desenhada | Linha de rota ligada ao scroll (`stroke-dashoffset`); nós acendem quando a linha passa por eles |
| **M06** | Narrativa sticky | Seção travada; o texto da esquerda troca por etapa e o visual da direita se transforma. Índice `01 / 05` em `mono-micro` |
| **M07** | Parallax leve | Camadas de fundo (grade, mapa de rede, luz) a 0.1 a 0.4 da velocidade do scroll. Nunca em texto |
| **M08** | Hero vivo | Mapa de rede em canvas: nós flutuam, rotas pulsam, o mouse atrai nós num raio de 140px e o hover no hub abre um cartão (seção 8.11, efeito 05) |
| **M09** | Marquee | Logos (stack ou clientes autorizados) em loop de 40s a 60s, pausa no hover, logos em `ink-500` que vão para branco no hover, bordas esmaecidas por máscara |
| **M10** | Hover de card | Spotlight e borda acesa seguindo o cursor (seção 8.8) + `translateY(-2px)` + mídia com escala 1.03 em `dur-slow` |
| **M11** | Botão | Cor em `dur-fast`; seta desliza 4px; primário acende: realce branco interno de 1px no topo + halo azul claro curto + halo ciano longo (estilo Glow/Brand) |
| **M12** | Transição de página | Cortina `#050505` sobe em 600ms (`ease-in-out`) e o conteúdo novo entra com M01. Implementar com View Transitions API quando disponível |
| **M13** | Scroll suave | Lenis com `lerp: 0.1`; desligado em toque e em movimento reduzido |
| **M14** | Menu mobile | Overlay em tela cheia; links em `h3` entram com stagger de 60ms |
| **M15** | Abas e indicadores | Indicador de 2px desliza entre abas (layout animation), `dur-base` |
| **M16** | Digitação da barra de pergunta | Placeholder digita a 40ms por caractere, pausa 1,8s, apaga a 20ms por caractere e passa para a próxima sugestão. Para quando o campo recebe foco |
| **M17** | Luz do card luminoso | A luz de topo passa de Default a Strong, a borda clareia no topo e o card ganha elevação, em `dur-base`. O centro da luz segue o cursor no eixo x |
| **M18** | Cadeia de números | Pílulas entram com stagger de 60ms; as setas entre elas desenham da esquerda para a direita |
| **M19** | Enxame de cursores [v0.8.3] | Só na página de Terceirização. Cursores com etiqueta de perfil constroem cada seção quando ela entra na tela: escrevem os títulos e pintam os blocos (molas criticamente amortecidas, sem overshoot). Cada seção revela sozinha em até 4,2 s; Esc pula a construção; com movimento reduzido, a página já aparece pronta. O cursor do visitante não muda |
| **M20** | Contorno neon que segue o cursor [v0.8.3] | Borda de 1px apagada; sob o cursor, o trecho mais próximo acende (radial de 260 a 280px) e, com o cursor sobre o card, o contorno inteiro acende com brilho, em `dur-base`. Nos modelos de contratação, a luz percorre a borda uma vez ao entrar na tela (`dur-cinematic`). Sem loop contínuo (9.5) |

### 9.5 Proibido

- bounce, elástico, shake, wobble;
- rotação de elementos de texto;
- loops chamativos perto de texto de leitura. **Exceção [v0.8.21]:** na seção Diferenciais da nova Home, os três quadros dos selos têm a luz ciano da S19 girando pela borda o tempo todo, uma volta a cada 3,6 s, com os quadros defasados, por pedido do usuário (E56); com movimento reduzido a luz fica parada. **Histórico [v0.8.31]:** no hero da página de Infraestrutura e Cibersegurança, o painel dos serviços (recusado e retirado na E68) passava sozinho pelos seis serviços, digitando a frase de cada um (18 ms por letra) e trocando de aba 3,5 s depois de terminar, por pedido do usuário (E67); pausa com o cursor ou o foco no painel e fora da tela, para de vez quando a pessoa escolhe uma aba e, com movimento reduzido, não passa sozinho.

**Exceção [v0.8.8]:** no hero da página Softwares e Aplicativos, os 4 cards de plataforma têm a borda animada girando o tempo todo, em revezamento do iOS ao Híbrido, cada um com uma cor (ciano, verde, violeta e violeta com ciano), por pedido do usuário; com movimento reduzido, as bordas ficam acesas e paradas. **Exceção [v0.8.4]:** o celular com WhatsApp do card de destaque da página de IA percorre as conversas em loop, por pedido do usuário (E39); o loop pausa fora da tela e com o cursor sobre o card, e com movimento reduzido mostra uma conversa parada. Na mesma página, o card do agente aberto no acordeão tem uma luz neon girando pela borda, também por pedido do usuário (E39); com movimento reduzido a luz fica parada. Ainda na página de IA, os cards de área não selecionados dão micropulos contínuos (com leve quique) para indicar que são clicáveis, também por pedido do usuário (E39); param no hover, fora da tela e com movimento reduzido;

**Exceção [v0.8.42, E79]:** na faixa de clientes da Política de Qualidade, os cards brancos dos logos flutuam o tempo todo (6px, ciclos de 4,8 s a 7,2 s, colunas defasadas), parados com movimento reduzido.
- animar tudo ao mesmo tempo na mesma dobra;
- scroll sequestrado que impede o usuário de sair da seção (sticky sim, travamento não);
- cursor customizado no site inteiro (permitido só um rótulo contextual sobre mídias, como "Ver case", em desktop).

### 9.6 Movimento reduzido

Com `prefers-reduced-motion: reduce`:

- sem scroll suave, parallax, animação do mapa de rede ou marquee;
- revelações viram fade de opacidade em 200ms;
- contadores mostram direto o valor final;
- hero 3D mostra um quadro estático;
- narrativa sticky vira lista de etapas normal.

### 9.7 Stack de movimento

| Necessidade | Ferramenta |
|---|---|
| Animações de componente e layout | Motion (`motion/react`, antigo Framer Motion) |
| Scroll suave | Lenis |
| Narrativas ligadas ao scroll complexas | Motion `useScroll`; GSAP ScrollTrigger só se o caso exigir |
| 3D em tempo real | React Three Fiber + drei |
| Transições de página | View Transitions API (Next.js) com fallback em Motion |

---

## 10. Componentes

Todo componente tem os estados: padrão, hover, foco visível, pressionado e desabilitado (quando aplicável). Desde a v0.5 o site usa só a superfície escura; as versões claras ficam para interfaces de produto que já são claras.

**Foco visível (todos os interativos):** `outline: 2px solid var(--focus-ring)`, `outline-offset: 2px`. Nunca remover o foco.

### 10.1 Botão

| Tamanho | Altura | Padding horizontal | Texto | Ícone |
|---|---|---|---|---|
| `lg` = padrão [v0.8, v0.8.75] | 52px | 26px | 15px / 500 (`button`) | 16px |
| `sm` [v0.8] | 40px | 18px | 14px / 500 (`small`) | 16px |

[v0.8.75] As páginas escrevem `btn btn-primary lg`; `lg` e o tamanho padrão são o mesmo (52px). Raio `radius-pill` em todos os botões [v0.8] (E34). Ícone à direita (seta `ico`), 10px entre texto e seta; no hover a seta anda 4px para a direita e, ao clicar, o botão desce 1px.

| Variante | Padrão | Hover | Pressionado | Desabilitado |
|---|---|---|---|---|
| **Primário** | fundo `brand`, texto `on-brand` (preto puro no site, 8:1) | fundo `brand-hover` + controle aceso: realce branco de 1px no topo, anel `light-near` a 45% e halos de 12px (`light-near`) e 34px (`brand`) (seção 8.8) | fundo `brand-pressed` | fundo `ink-750`, texto `ink-500` |
| **Primário com luz** [v0.8.36, v0.8.75] (`btn-primary btn-luz`) | igual ao primário, com 2px de borda por onde passa a luz: um arco cônico `light-near` → `light-core` dá uma volta pela borda ao entrar na tela (`dur-cinematic`, depois de `dur-slow`) | a luz gira em loop (`dur-cinematic`, linear) enquanto o cursor está sobre o botão | igual ao primário | igual ao primário |
| **Secundário** | transparente, contorno interno de 1px em branco a 16%, texto `fg` | contorno branco a 34%, fundo branco a 3% | desce 1px | borda `ink-750`, texto `ink-600` |
| **Link** | texto `brand-text` + seta | seta +4px | `brand-pressed` | `fg-subtle` |
| **Ícone** | 40px × 40px, borda `border` | borda `border-strong` | fundo `surface` | opacidade 40% |

No claro [v0.8.75]: primário igual; secundário com texto `fg` (preto) e contorno `border-strong`; sobre painel azul (`azul-600`), secundário com texto branco e contorno branco a 55%.

**Onde cada um aparece no site [v0.8.75]:**

| Lugar | Botões |
|---|---|
| Hero | `btn-primary btn-luz lg` + `btn-secondary lg`, também no hero com foto |
| Card final (S14) | `btn-primary lg` + link com seta |
| Menu | `btn-primary sm` "Diagnóstico gratuito" e link "Rumo AI ↗" |
| Cards, verso dos cards e faixas internas | `btn-secondary sm` ou `btn-primary sm` |
| Ação em lista (Desafios da Home) | Pílula de 52px com o contorno do secundário (texto `button`, centrado, padding de 20px) + círculo de 52px em `brand` com a seta de 18px em `on-brand`. A pílula nomeia o destino e o círculo é a ação; a seta anda 3px no hover da linha |
| Formulário (Contato) | Pílula `brand` com o círculo da seta ao lado, como na referência do usuário (E109) |
| Formulário (Terceirização) | `btn-primary` de 52px no pé do formulário |

Regras: um CTA primário por seção (manual 4.5); o primário com luz é o CTA principal do hero (na Softwares e na Sobre ele também aparece no meio da página); botão primário nunca ocupa largura total em desktop; rótulos de verbo + objeto ("Solicitar proposta", "Fale com um especialista").

### 10.2 Link em texto

- Em parágrafo: `fg` ou `brand-text`, **sublinhado** de 1px com `text-underline-offset: 3px` a 40% de opacidade, que vai a 100% no hover [EVOLUÇÃO: o manual pede links sem sublinhado; em texto corrido, a acessibilidade exige uma pista além da cor].
- Fora de parágrafo (navegação, cards, "ver todos"): sem sublinhado, com seta.

### 10.3 Label (eyebrow) e tags

| Componente | Especificação |
|---|---|
| **Top headline [v0.8.36, E72]** | Modelo da página de IA (`.micro-l`) em todas as páginas, no hero e acima dos títulos de seção: ponto de 6px em `brand`, gap de 10px e texto em `font-mono`, `label` (12px), espaçamento `label`, caixa alta, peso 400, cor `fg-muted`. **Sem caixa em volta:** nada de pílula, fundo ou contorno. Substitui o rótulo com o ícone 3 × 3, o eyebrow em azul, o olho em degradê e a pílula da Terceirização. Cor por superfície [v0.8.75]: `ink-400` no preto, `ink-600` no claro neutro, branco no painel azul; a bolinha fica sempre em `brand`. Nos cards de produto (Home, Softwares), o rótulo "Produto · Setor" usa o mesmo tipo, mas em `brand-text` (ver P14) |
| **Label de seção** | `label`, `brand-text`, opcionalmente precedido de um nó de 4px ou de `//` em `mono-micro`. Desde a v0.8.36, os rótulos acima dos títulos usam a top headline |
| **Tag de categoria** | Pill de 28px de altura, padding 12px, `label` sem caixa alta e em 13px, borda `border`, texto `fg-muted` |
| **Tag ativa (filtro)** | Borda `rumo-a28`, fundo `rumo-a08`, texto `fg` |
| **Tag no claro** | Fundo `ice-100`, borda `ice-300`, texto `rumo-700` |
| **Status** | Ponto de 6px em `success` + texto `small`. Só para status real |

### 10.4 Campos de formulário

| Item | Escuro | Claro |
|---|---|---|
| Altura | 48px (textarea a partir de 120px) | 48px |
| Fundo | `ink-850` | `ice-0` |
| Borda | `ink-750` → hover `ink-700` | `ice-200` → hover `ice-300` |
| Foco | borda `rumo-500` + anel de 3px `rumo-a16` | borda `rumo-700` + anel `rumo-a16` |
| Texto | 16px, `fg` | 16px, `ice-900` |
| Placeholder | `ink-500` | `ice-500` |
| Label | Acima do campo, 14px / 500, `fg-muted` | `ice-700` |
| Erro | Borda `error` + mensagem 13px em `error` com ícone `AlertCircle` | idem com `error-on-light` |
| Raio | `radius-md` | `radius-md` |

Formulário principal: **Diagnóstico Técnico Gratuito** (nome, e-mail corporativo, empresa, cargo, desafio principal). Sucesso com status verde + mensagem humana.

Formulário de proposta da Terceirização [v0.8.73, E111]: envia para a mesma API do Contato. O campo Telefone virou Celular obrigatório, com a mesma máscara e validação; perfil, senioridade e formato vão no campo mensagem. Sem a API (GitHub Pages), a falha aparece abaixo do botão com o WhatsApp e o e-mail comercial.

Formulário de Contato [v0.8.71, E109]: os campos seguem a API do site (`POST /api/contact-submissions`), sem mudar o backend: Nome, E-mail, Celular (com DDD, 11 dígitos, máscara `(31) 99999-9999`) e Empresa obrigatórios; Segmento (lista) e Mensagem opcionais. Validação ao sair do campo e no envio, com o erro embaixo do campo. Campos preenchidos em `surface-tint` sem contorno, 48px de altura e `radius-md`; foco com fundo branco, contorno `rumo-700` e anel de 3px. Botão em pílula no azul da marca com o círculo da seta ao lado, como na referência. Sucesso com a bolinha `success` e mensagem humana; falha oferece o WhatsApp comercial e o e-mail comercial.

### 10.5 Navegação

| Item | Especificação |
|---|---|
| Altura | 72px (desktop) · 64px (mobile) |
| Estado inicial | Transparente sobre o hero |
| Depois de 40px de scroll [v0.8.1] | Vidro escuro (seção 5.5) |
| Ao rolar | Fica sempre visível [v0.8.1] |
| Logo | Canto superior esquerdo (manual 11.5), altura de 28px (mínimo 24px) |
| Links [v0.8.1] | Serviços, Produtos, Sobre, Carreiras, Blog e Contato [v0.8.72, E110]; 14px, branco a 78% → `fg` no hover; Serviços e Produtos com seta para baixo; sem indicador de página ativa |
| Direita | Link "Rumo AI ↗" + botão primário `sm` "Diagnóstico gratuito" |
| Lista de Serviços e Produtos [v0.8.2] | Lista simples, só com os nomes das subpáginas, nada de ícone, descrição ou card de destaque (o mega menu foi recusado, E36). Exceção em Produtos [v0.8.65, E103]: ao lado de cada nome, o segmento atendido numa frase curta, em `text-caption` e `fg-subtle`, alinhado à direita (no celular, embaixo do nome); ordem: Outsourcing de TI, PriceFleet, DataCar, SGAE, Genial, Telemedicina Veterinária, Agente de RH. Serviços: Terceirização, Softwares e Aplicativos, Inteligência Artificial, Infraestrutura [v0.8.7, E42]. Produtos: PriceFleet, DataCar, SGAE, Genial. Painel `bg-sunken`, `radius-lg`, fio interno `border` e `shadow-float`, a 18px abaixo do link; itens de 14px em `fg-muted`, com fundo branco a 4% e `fg` no hover. Abre ao passar o cursor ou no clique, uma lista por vez; fecha ao sair, com Esc ou clicando fora. Entrada em `dur-fast` (E37) |
| Lista no celular [v0.8.2] | No overlay, os itens aparecem recuados 16px abaixo de Serviços e de Produtos, em `h4` / 500 `fg-muted`; o overlay rola se não couber e fecha ao tocar num link |
| Mobile [v0.8.1] | Botão de menu abre overlay em tela cheia quase preto (97%), links em 28px / 600 e botão primário "Diagnóstico gratuito" logo abaixo dos links |

### 10.6 Cards

| Card | Anatomia | Notas |
|---|---|---|
| **Luminoso** (grades de serviço) | Mini-interface ilustrativa no topo (zona de altura fixa) → número mono `01` em ciano → título → descrição → CTA | Luz de borda de topo (`Light/Top Edge`, seção 8.8), Strong no hover, spotlight no cursor. Ver 10.8 |
| **Serviço** (listas simples) | Ícone 24px (esquerda) → `h4` → `small` em `fg-muted` → link com seta | `surface`, borda, `radius-lg`, padding 32px, spotlight |
| **Diferencial** [v0.5] | Disco 48px com aro ciano 32% e ícone em `light-near` → título `h4` → descrição | Card escuro com borda acesa, luz de topo e spotlight no cursor. Substitui o container tonal claro |
| **Bento (serviços na home)** | Células de tamanhos diferentes; a maior tem visual próprio (rota, mockup ou foto) | Nunca células iguais com ícone centralizado. [v0.5] Todo card tem CTA (verbo + objeto: "Conhecer a Sustentação 24/7"), sempre no pé do card; cards da mesma linha têm a zona de visual com a mesma altura (200px), para títulos, descrições e CTAs ficarem alinhados |
| **Case** | Mídia 16:10 com tratamento dark → logo do cliente (real, autorizado) → tag de setor → métrica em `h3` + rótulo → título | Hover: mídia 1.03, rótulo de cursor "Ver case" |
| **Produto** | Logo do produto → `h4` → descrição → mockup real → link "Conhecer ↗" | Luz de topo na cor `accent` (máscara alfa em Screen) + fio branco |
| **Artigo** | Imagem 16:9 → tag → `h4` → `caption` com data e tempo de leitura | Seção escura; título vai para `light-near` no hover |
| **Stat** | `stat` em `fg` + unidade em `fg-muted` → `small` com o rótulo | Separadores verticais de 1px entre stats |
| **Depoimento** | Citação em `lead` peso 300 → nome, cargo, empresa, logo | Somente depoimentos reais, com autorização |
| **Avaliação do Google** [v0.5] | Estrelas (nota real) → trecho da avaliação → avatar com iniciais, nome, cargo ou empresa e mês/ano | Card escuro com spotlight. Só avaliações reais do perfil da empresa, texto exato, com autorização. Enquanto não houver, o card mostra "Aguardando avaliação" |
| **Pergunta frequente** [v0.5, v0.8.75] | Desde a v0.8.5 segue a S13: pergunta em `body` (17px) peso 400 → "+" num círculo de 28px com contorno, que gira para "×" em `brand` → resposta em `body` `fg-muted` | Acordeão com uma pergunta aberta por vez, fio de 1px entre itens, primeira aberta. Abre em `dur-base` |

### 10.7 Demais componentes

| Componente | Especificação |
|---|---|
| **Acordeão (FAQ)** | Padrão da S13 [v0.8.75]. Linhas com borda inferior `border`; pergunta em `body` (17px) / 400; ícone `Plus` que gira 45°; conteúdo em `fg-muted`; altura anima em `dur-base` |
| **Abas** | Texto 15px / 500; indicador de 2px em `brand` deslizando (M15) |
| **Linha do tempo** | Rota horizontal (desktop) ou vertical (mobile) com nós; ano em `mono-micro` + título `h4` + texto curto. Começa em 1997 |
| **Logo wall** | Logos monocromáticos `ink-500`, altura óptica igual (24px a 32px), em grid ou marquee (M09). Exceção [v0.8.42, E79]: na Política de Qualidade, logos nas cores originais em cards brancos flutuantes |
| **Faixa de selos** | ISO 9001 e GPTW (arquivos oficiais), pequenos, direto no fundo, sem caixa ou tarja |
| **Breadcrumb** | `caption`, separador `/` em `fg-subtle`, item atual em `fg` |
| **Paginação** | Botões ícone + números `small`; atual com borda `rumo-a28` |
| **Tooltip** | Fundo `ink-800`, borda `ink-700`, `caption`, `radius-sm` |
| **Toast** | Nível 3, ícone de status + mensagem; some em 5s |
| **Rodapé** [v0.8.1] | No fundo da página (preto infinito), com fio de 1px no topo. Cinco colunas: logo, frase "Desenvolvemos pessoas para transformar negócios." e selos ISO + GPTW (56px); Serviços; Produtos; Empresa; Contato com o endereço da sede. Títulos das colunas em mono maiúsculo `fg-subtle`, links em 14px. Abaixo dos selos, as redes sociais [v0.8.69, E107]: TikTok, Instagram, Facebook e LinkedIn, nessa ordem, em círculos de 40 px com fio branco a 16%, ícone em traço de 18 px; ao passar o mouse, preenchem no azul da marca (`rumo-500`) com o ícone branco; abrem em nova aba. Endereços: os da assinatura de e-mail v10 aprovada. Barra final com fio de 1px, razão social, CNPJ, ano e "Desde 1997 · Lagoa Santa, MG". WhatsApp comercial [v0.8.70, E108]: botão fixo no canto inferior direito de todas as páginas, sempre visível (68 px, 60 px no celular, a 24 px das bordas, 16 px no celular), no azul da marca (`rumo-500`, `rumo-600` no hover) com sombra `shadow-lg` e ícone branco; ao passar o mouse, sobe 2 px. Ao lado dele, na mesma linha e com a mesma altura do botão (para não cobrir o conteúdo), um aviso branco em duas linhas (`radius-xl`, `shadow-lg`, ponta virada para o botão, até 300 px): "**Fale com a gente!** Clique e fale direto com o comercial pelo WhatsApp." (no celular, sem "com o comercial"), que aparece 2,5 s depois de abrir a página, também leva à conversa e tem um X para fechar; fechado, não volta até o fim da sessão. Abre a conversa com o número comercial e a mensagem pronta "Olá, vim pelo site da Rumo e quero falar com o time comercial". Fica dentro do `<footer>` para os geradores o copiarem junto; fica abaixo do menu (`z-index` 90) |
| **Link de pular** | "Pular para o conteúdo", visível no foco |

### 10.8 Padrões aprovados no benchmark (v0.2)

Seis propostas aprovadas em 2026-10-22 depois da análise de quatro referências (Lumora, Verity, Signal e Optivio). No Figma: página 07 · Componentes, prancha "Novos padrões".

| # | Padrão | Origem | Especificação na Rumo |
|---|---|---|---|
| 01 | **Título em degradê e azul** [v0.8.17] | Lumora, Signal | Texto em `heading-gradient` e trecho principal em `brand-text` (seção 3.4, E52). Antes: 1ª frase `fg`, 2ª `heading-secondary` |
| 02 | **Manifesto que acende** | Signal, Lumora | H2 52px, até 45 palavras, de `fg-unlit` a `fg` com o scroll (M03), uma palavra-chave em `brand-text`. Um por página, logo depois do hero |
| 07 | **Container de diferencial** [v0.5] | Optivio | Antes tonal azul-gelo em seção clara; desde a v0.5 é card escuro com borda acesa, spotlight e ícone em disco com aro ciano |
| 13 | **Card luminoso** | Lumora, Verity | `Card/Luminous`: luz de borda de topo com fonte quase branca (seção 8.8), mini-interface ilustrativa (`MiniUI/Squad`, `Code`, `Tickets`, `Ask`, `Shield`), número mono + título + descrição. Hover M17 |
| 14 | **Barra de pergunta** | Lumora | `Ask Bar`, 640 × 64, vidro (blur 12) + controle aceso (seção 8.8): borda clara no topo que vira ciano embaixo, fio branco no centro do topo, realce interno e halos azul claro e ciano. Placeholder "Do que sua operação precisa?" digita sugestões (M16). Enviar leva a `/diagnostico-gratuito` com o desafio preenchido. É a ação principal do hero, com chips de sugestão e link para o diagnóstico abaixo |
| 21 | **Cadeia de números** | Signal | `Proof Chain`: 4 `Proof Pill` com setas entre elas, uma em destaque (ciano): +70.000 demandas entregues → < 2% de taxa de erro → 24/7 sustentação crítica → 1 parceiro de continuidade. Entrada M18 |

Regras comuns:

- Mini-interfaces e filas de chamados são **ilustrativas**: status genéricos, nenhum número inventado.
- A cadeia só usa fatos de `rumo-cowork/knowledge/rumo.md`.
- A luz do card luminoso segue a anatomia da seção 8.8 (fonte, núcleo, corpo, queda). Continua proibido brilho em logo, símbolo, ícone ou texto.
- Ao trocar o ícone de um `Card/Tonal` no Figma, reaplique `brand` no traço (a troca volta o ícone para `fg-muted`).

---

## 11. Biblioteca de seções

Seções reutilizáveis para montar as páginas. Cada uma tem um protagonista.

| Código | Seção | Protagonista | Superfície | Efeitos permitidos |
|---|---|---|---|---|
| **S01** | Hero | Display centralizado + barra de pergunta | Escura | Mapa de rede vivo, véu central, HUD (relógio, metadados, contador) |
| **S02** | Hero de página interna | `h1` + visual | Escura | Dot grid ou foto com fade. **[v0.8.26]** Ou fios que convergem no símbolo (E62): composição centralizada, símbolo da Rumo num disco com aro ciano que gira, fios finos em `border-strong` do símbolo até o logo, cada item do menu, as laterais e os botões, uma onda de luz em `brand` que corre por todos os fios ao mesmo tempo, também ao clicar no símbolo. **[v0.8.29]** Sem uso desde a E65. **[v0.8.30]** Ou moldura de linhas nas bordas do conteúdo, texto centrado e card com foto sobre uma faixa de pixels em degraus em degradê de ciano, fechada por uma faixa de riscas (E66). **[v0.8.31]** No card, o painel dos serviços (E67). **[v0.8.32]** Ou hero dividido (E68): texto nas colunas 1 a 6 (h2 de 48 px, lead e botões pequenos) e, nas colunas 7 a 12, uma foto real num card sobre a faixa de pixels em degraus, com um selo de status de ponto verde pulsando. **[v0.8.35]** Ou hero com foto inteira (E70, E71): a foto cobre o hero todo, por trás do menu, com overlay escuro da esquerda e da base; texto e botões embaixo nas colunas 1 a 7 (h2 de 48 px) e, embaixo nas colunas 9 a 12, um card branco (`ice-0`, texto `ice-900` e `ice-500`) com ícones de serviços sobrepostos como avatares e uma chamada. No celular, a foto fica no alto e o card vem depois dos botões. Histórico [v0.8.33]: hero em bento (E69): texto nas colunas 1 a 6 e, nas colunas 7 a 12, uma grade de blocos (foto em duas linhas, bloco verde do NOC, bloco claro com chamada e, embaixo, a faixa de pixels em degraus) |
| **S03** | Manifesto e prova | Manifesto que acende + faixa de provas | Escura; ciano durante o pin [v0.7] | No desktop: seção travada (pin) por cerca de 2,4 telas de rolagem, fundo preto → ciano → preto, palavras acendem com a rolagem, provas com contador e luz. No celular: sem pin, fundo preto (E30) |
| **S03b** | Faixa de prova (alternativa) | Stats reais + selos | Escura | Contadores (M04) |
| **S04** | Serviços em bento | O grid | Escura | Spotlight |
| **S05** | Narrativa sticky | Etapas | Escura | Rota (M05), índice mono |
| **S06** | Destaque Rumo AI [v0.8.6] | Título + demonstração. Na página de IA: card dark com o WhatsApp Web e o RD Station CRM em tela cheia, um por vez, em loop (2.10, 2.11) | Escura | Luz direcional, dot grid |
| **S07** | Produtos | Cards de produto | Escura | Acento por card |
| **S08** | Cases | Carrossel ou grid de cases | Escura ou clara | Hover de card |
| **S09** | Pessoas e cultura | Fotografia real | Escura | Fade radial |
| **S10** | Diferenciais | Quatro cards de diferencial | Escura [v0.5] | Spotlight nos cards |
| **S10b** | Faixa de tecnologias [v0.5, v0.8.5] | Logos da stack (`rumo-cowork/knowledge/rumo.md`, seção 5.1) em marquee, dentro do grid, num bloco `ink-950` com contorno de 1px, cantos `radius-lg` e as pontas esmaecendo para o preto; cada tecnologia numa célula de 88px com divisória vertical, logo de 32px e nome de 20px (E40) | Escura | M09. Na Home, logo abaixo do hero; na página de IA, no pé do hero, sem legenda |
| **S11** | Diagnóstico gratuito | Oferta + CTA | Escura | Luz de topo no painel, HUD |
| **S12** | Conteúdo e notícias [v0.8.1] | Cards de artigo ou notícia. Na Home, "Notícias": três cards escuros (certificação, cultura, inovação) com imagem conceitual e link "Ver todas as notícias" | Escura [v0.5] | Hover de card |
| **S13** | Perguntas frequentes [v0.5, v0.8.5] | Padrão único em todas as páginas, o da página de IA (E40): cabeçalho à esquerda com `h2` "Perguntas frequentes" e uma frase de apoio, link para falar com o time alinhado à direita; abaixo, a lista ocupa o grid inteiro, da esquerda à direita, com fio de 1px entre as perguntas e no fim, pergunta em `body` (17px) peso 400 [v0.8.75, como está no ar] e "+" num círculo de 28px com contorno à direita, que gira para "×" em `brand` quando aberta. Todas começam fechadas e só uma abre por vez | Escura | Nenhum. Respostas só com fatos de `rumo-cowork/knowledge/rumo.md` |
| **S14** | CTA final | `h1` + um CTA | Escura | Dot grid com spotlight + luz de topo. **[v0.8.36, E72]** Em todas as páginas, menos na Terceirização (formulário): o card da página de IA, `radius-panel`, com a ampulheta de pixels da Home por trás, grade de pontos com foco de luz que segue o cursor, rótulo `micro-l`, `h2` em degradê e azul, lead, botão primário e link, como na página de IA. É a última seção da página, depois do FAQ |
| **S15** | Linha do tempo | Rota 1997 → hoje | Escura | M05 |
| **S16** | Corpo de leitura | Texto 720px | Escura [v0.5] | Nenhum |
| **S17** | Avaliações do Google [v0.8] | Só as duas fileiras de cards em loop, em sentidos opostos, com as bordas sumindo (sem título visível) | Escura | M09, pausa sob o cursor. Card escuro; borda em degradê neon azul só com o cursor sobre ele; avatar ilustrado vetorial e colorido (E33), nome, cargo e depoimento. **[PENDENTE]** Os depoimentos atuais são ilustrativos (pessoas e textos fictícios, marcados "Ilustrativo" no card) e precisam ser trocados por depoimentos reais autorizados antes de publicar |
| **S19** | Marca em vidro, história e serviços [v0.8] | Wordmark em vidro (2.8) → linha do tempo → serviços em cards laterais → encerramento na ampulheta de pixels, com o símbolo em vidro como fio condutor | Escura | O símbolo sai do vão do wordmark passando por baixo das letras, fica no centro-direita enquanto os anos deslizam (linha com ponto e etiqueta do estágio: início, ascensão, expansão, premiados, reconhecimento), vai ao centro e desce em linha reta entre os cards dos serviços, e para no gargalo de uma ampulheta de pixels de uma tela (efeito do hero da Sluice), com o CTA do diagnóstico logo abaixo, subindo com a página; em seguida vem a S17 Avaliações. Giro contínuo no eixo Y, uma volta a cada 9 s; o canvas usa mescla `screen` para o preto do vidro não cobrir o conteúdo. Cards dos serviços com imagem conceitual gerada por IA (7.4), ícone, título `h3` e "Ver detalhes": o card gira no eixo Y (passar o cursor ou clicar) e o verso traz descrição, tópicos e CTA. No celular: símbolo plano no wordmark e conteúdo em lista (E31) |
| **S18** | Especialistas [em revisão, v0.8.1] | Quais tipos de profissionais a Rumo aloca e em quais níveis de senioridade, do estagiário ao sênior ou especialista. Nada além disso | Escura | Não está em nenhuma página publicada. O layout será definido a partir de uma referência do usuário, com esboço aprovado antes de construir (E36). Perfis só de `rumo-cowork/knowledge/rumo.md` 5.1 |
| **S24** | Faixa de perfis profissionais [v0.8.24] | Slider dos 16 perfis da base (5.1) com emblema `dm-*`, logo abaixo do hero | Bloco escuro com divisórias | Loop horizontal de 56 s; parado com movimento reduzido |
| **S25** | Quem somos [v0.8.24] | Card claro com rótulo, título "Sobre a *Rumo*" e dois parágrafos da história (E49) | Card claro sobre o preto (exceção E49) | Faixa de pixels em gravata atrás do card (E59) |
| **S26** | Desafios [v0.8.24] | Título e lista numerada de desafios; cada linha leva ao serviço que resolve | Escura | Cards em pilha ao rolar; números em 300 (E60) |
| **S27** | Serviços em grade [v0.8.24] | Seis cards 3 × 2 com ícone na cor do serviço (E50) | Escura | Hover do card |
| **S28** | Certificações e parcerias [v0.8.24] | Três quadros com pílula e selo (ISO, GPTW, Microsoft Partner) e três cards com ícone | Escura, quadros em `ink-1000` (E54) | Luz ciano girando pela borda dos quadros (E56) |
| **S29** | Tradição no setor financeiro [v0.8.24] | Mosaico de fotos, faixa "Empresas que confiam na Rumo" (logos em cinza) e avaliações reais em slider | Escura | Loop dos logos; slider com setas |
| **S30** | Produtos próprios [v0.8.24] | Dois cards lado a lado (PriceFleet, SGAE) e um largo (DataCar), cada um com foto ou peça do produto (E57, E58) | Escura | Nenhum |

---

## 12. Arquitetura do site e templates de página

### 12.1 Mapa do site (proposta)

```
/                               Home
/servicos                       Hub de serviços (itens e ordem do menu, v0.8.2)
  /terceirizacao                Terceirização (Outsourcing de TI, carro-chefe)
  /softwares-e-aplicativos      Softwares e Aplicativos (sistemas sob medida e aplicativos mobile, v0.8.7)
  /inteligencia-artificial      Inteligência Artificial (Rumo AI) + link para rumoai.io
  /infraestrutura               Infraestrutura (e Cibersegurança)
/diagnostico-gratuito           Landing de conversão (CTA global)
/produtos                       Hub de produtos (itens e ordem do menu, v0.8.2)
  /pricefleet                   → página resumo + link pricefleet.com.br
  /datacar
  /sgae
  /genial
  /telemedicina-veterinaria, /agente-rh, /outsourcing   Cases no modelo de produto (E102)
  /sofi                         Fora do menu por ora; segue no rodapé
/cases                          Hub de cases (filtro por setor)
  /[case]                       Case
/sobre                          História, missão, cultura, ISO, GPTW
/carreiras                      Rumo Academy, cultura, vagas
/blog                           Hub de artigos
  /[artigo]                     Artigo
/contato                        Contato
```

### 12.2 Home

| # | Seção | Conteúdo (a definir na etapa de copy) |
|---|---|---|
| 1 | S01 Hero | Display "Seu time de TI, sem complicações." + lead com os quatro serviços em azul (terceirização de profissionais, desenvolvimento de software e aplicativos, soluções com IA e suporte de infraestrutura, E48) + dois botões no padrão do hero de Softwares: "Falar com um especialista" (contato) e "Conheça a nossa história" (linha do tempo da S19) [v0.8.13] |
| 2 | S19 Marca em vidro, história e serviços [v0.8; logo depois do hero desde a v0.8.12] | Wordmark em vidro; linha do tempo (1997, 2004, 2009, 2011 e hoje, texto do usuário); os cinco serviços em cards que giram; encerramento na ampulheta de pixels com o símbolo. Substitui a S04 e a S18 na Home (E31) |
| 3 | S17 Avaliações do Google [v0.8] | Resumo "5,0 · 28 avaliações no Google" e duas fileiras de cards em loop com avaliações reais do perfil (cinco de clientes e uma de quem trabalhou na Rumo, por pedido do usuário), com o texto como está no Google, o nome com a inicial do sobrenome e a foto de perfil do Google, usada com autorização, ou as iniciais [v0.8.13] |
| 4 | S12 Notícias [v0.8] | "Acontece na Rumo. Novidades e conquistas.", em cards escuros separados: novidades, eventos e conquistas (ISO 9001, GPTW, Rumo AI), com imagens conceituais geradas no Figma no padrão dos serviços |
| 5 | S13 Perguntas frequentes [v0.5] | Sete perguntas com respostas da base institucional |
| 6 | S14 CTA final | Assinatura da estratégia: "Não estamos presentes apenas na entrega. Estamos presentes na continuidade." |
| Fora da Home [v0.7] | S05 Narrativa sticky · S10 Diferenciais · S18 Especialistas [v0.8] | Na Home quebravam o fluxo de leitura (E27). Ficam para a página de Terceirização, publicada na v0.8.3 (12.3) |
| Fase 2 | S06 Rumo AI · S07 Produtos · S08 Cases · S09 Pessoas | Entram quando houver assets, cases autorizados e fotos reais |

### 12.3 Página de serviço

**Terceirização (`/servicos/terceirizacao/`), publicada na v0.8.3 (E38).** Ordem: S02 hero centralizado com bento de seis cards (foto de profissional real e autorizado, contorno neon da S17 no hover) → S10b clientes em marquee (M09, logos autorizados) → modelos de contratação em pilha fixa, cards pretos com um neon por card (2.9, M20) → S18 lista dos 16 perfis em quatro colunas, só texto → S10 seis diferenciais em 3 × 2 com contorno neon que segue o cursor (M20) → S05 como funciona em quatro etapas interativas (abas com setas do teclado) → S13 perguntas frequentes → S11 formulário de proposta (perfil, senioridade travada quando o perfil é "Ainda não sei", formato, contato e mensagem; o envio vai para a API do site, a mesma do Contato, com perfil, senioridade e formato no campo mensagem e o celular obrigatório [v0.8.73, E111]). A página inteira é construída pelo enxame de cursores (M19).

**Inteligência Artificial (`/servicos/inteligencia-artificial/`), aprovada na v0.8.4 (E39).** Ordem, na lógica de venda definida pelo usuário: S02 hero (luz de cima, grade, marcas nos cantos, esfera de partículas com "AI" que se forma ao carregar, título embaixo à esquerda alinhado pelo topo com o texto e o CTA, faixa `.tech` com as ferramentas num bloco escuro com divisórias) → S03 frase de efeito e três números de mercado com fonte → S06 demonstração "Na prática" (v0.8.6, E41): card dark com o WhatsApp Web e o RD Station CRM em sequência → S04 três cards de área que funcionam como abas (o selecionado com borda animada na cor da área, ciano, verde ou violeta; os outros esmaecidos e com micropulos) → S04 os agentes da área escolhida em acordeão de cards, o aberto com borda animada na cor da área → S05 como trabalhamos em quatro cards de etapa com "o que você recebe" → S14 consultoria com a ampulheta de pixels da Home por trás do card no padrão do CTA final da Home → S13 perguntas frequentes. Ícones no padrão da Terceirização (disco escuro com aro e ícone na cor do contexto). Números de mercado só com fonte citada; nada de soluções próprias (Sófi, recrutador) nem de números institucionais repetidos.

Para as próximas páginas de serviço, o roteiro abaixo continua como ponto de partida. Antes de construir, o esboço da página inteira (ordem dos blocos e layout de cada um no grid de 12 colunas) precisa ser aprovado, com todo o conteúdo alinhado ao `.wrap` e pouca variação visual entre as seções (E36). O roteiro abaixo é ponto de partida, não template obrigatório.

S02 hero (label do serviço, `h1`, lead, CTA diagnóstico) → dor da persona → S05 como funciona → modelos de contratação (ex.: Time & Materials e Escopo Fechado no Outsourcing) → S10 stack → S08 case relacionado → S13 FAQ → S14 CTA final.

### 12.4 Página de produto

**Modelo padrão das páginas de produto [v0.8.37, E73, aprovado em 2026-12-13].** Toda página de produto (`/produtos/<produto>/`) segue a página do PriceFleet, que substitui o modelo anterior (hero com mockup → bento → integrações → case). Conteúdo, imagens e ordem vêm da página do produto no portfólio de cases; fatos só depois de confirmados em rumo.md.

1. **Hero (preto):** foto com traçado preto de 4px por dentro da borda nas colunas 1 a 6; nas 8 a 12, top headline do padrão (bolinha azul), título em `text-h2` com no máximo 3 linhas (encurte a frase, não mude a diagramação), lead e botões do padrão (`btn-primary btn-luz lg` + `btn-secondary lg` "Conhecer o [produto] ↗"). Sem trilha de navegação.
2. **Sobre o projeto (branco):** título centrado e texto em duas colunas.
3. **Serviços prestados (cinza):** três cards brancos com ícone.
4. **O desafio (preto):** linhas com foto P&B à esquerda e número, título e texto à direita.
5. **A solução (branco, cinza, branco):** cada tela real do sistema na sua faixa, em moldura de navegador clara, com card de texto avançando sobre ela e alternando os lados.
6. **Os resultados (preto):** título, texto e foto à esquerda; números grandes com contagem à direita.
7. **Perguntas frequentes (branco)** e **card final do padrão (preto)**.

Cores: no preto, o padrão do site (ciano nos botões, nos trechos destacados, nas top headlines e no card final). Nas faixas claras, tom neutro (`<html data-tom="neutro">`, tokens.css seção 4): branco `ink-0` e cinza `ink-50`, nunca o gelo azulado, e títulos 100% pretos. Números de tópico (01, 02, 03) em `brand-text`, azul. Sem o acento verde ou outra cor de produto. Nomes de clientes e usuários nas telas ficam desfocados. Gerador comum [v0.8.38, E74]: `.claude/fontes-paginas/produto/modelo.mjs`; cada produto tem um `gerar.mjs` só com o conteúdo. Telas que já são mockup de aparelho entram sem a barra do navegador (`solta: true`).

**PriceFleet [v0.8.37, E73]:** `/produtos/pricefleet/`, primeira página no modelo, com as integrações FIPE, DataCar, Locavia e BlueFleet no card de automação dos serviços prestados.

**SGAE [v0.8.38, E74]:** `/produtos/sgae/`, sem site próprio: o segundo botão da hero é "Fale com um especialista". Nas telas do app, nomes e endereços de moradores ficam desfocados. Os resultados citam AMSJA e VESAN, com autorização do usuário.

**DataCar Navigator [v0.8.39, E75]:** `/produtos/datacar/`, com o site do produto no segundo botão da hero e no card final. A página lembra que preço anunciado não é preço negociado (regra da base). As três telas do portfólio entram sem a barra do navegador e foram associadas ao recurso que cada uma mostra.

**Genial [v0.8.43, E81]:** `/produtos/genial/`. O Genial é ferramenta interna da Rumo, sem demonstração nem site próprio: os botões da hero e do card final levam a um sistema sob medida (e-mail do comercial e Softwares e Aplicativos). Nas telas do portfólio e no celular da hero, os nomes de colaboradores ficam desfocados; as três telas foram associadas ao recurso que cada uma mostra.

**Telemedicina Veterinária, Agente de RH e Outsourcing de TI [v0.8.64, E102]:** `/produtos/telemedicina-veterinaria/`, `/produtos/agente-rh/` e `/produtos/outsourcing/`, geradas por `.claude/fontes-paginas/<slug>/gerar.mjs` com o modelo comum. O campo `rotulo` troca a micro label da hero ("Case Rumo · Telemedicina Veterinária", "Rumo AI · Agente de RH", "Serviço Rumo · Outsourcing de TI"). Os botões do card final levam ao serviço de cada uma: Softwares e Aplicativos, Inteligência Artificial e Terceirização.

**Sobre a Rumo [v0.8.44, E82]:** `/sobre/`. Página institucional no preto do site, sem faixas claras, com uma diagramação diferente por seção: hero com o lema e a foto do time, manifesto com números, linha do tempo horizontal presa à rolagem no desktop (lista vertical no celular), bento de reconhecimentos, missão, visão e valores com a prática de cada um, mosaico do trabalho na Rumo, Rumo em Movimento, diferenciais com logos autorizados (base, 16.3) e dois cards finais, um para empresas e outro para talentos. Fotos que ainda não chegaram ficam em espaço demarcado. Menu (A empresa), menu do celular e rodapé de todas as páginas apontam para ela. Gerador em `.claude/fontes-paginas/sobre/montar.mjs`. **[v0.8.45, E83]:** a página passa a alternar o preto com faixas brancas, cinzas e azuis (tom neutro e `azul-600`, como na Qualidade), a capa vira editorial, com título grande, foto larga, card flutuante e abas e a história vira uma linha do tempo vertical que se preenche com a rolagem. **[v0.8.46, E84]:** a página é refeita inteira na composição da referência Sterling: fundo branco com o gelo do tema claro (sem o tom neutro) e painéis pretos arredondados (`radius-panel`), recuados 10 px das bordas da tela. Ordem: capa em painel com brilho azul na base e card de vidro do GPTW; faixa de frases; quem somos com rostos do time, manifesto que se acende e três números em cards de gelo; faixa de logos; as quatro frentes em cards que se empilham com a rolagem; três produtos próprios; reconhecimentos num painel de gelo com foto e três linhas confirmadas; linha do tempo horizontal presa à rolagem; setores que se acendem ao lado da foto do time; cultura com o título preso no centro e cards pretos subindo pelas laterais; duas visões (empresas e #TimeRumo); Rumo em Movimento; perguntas; e CTA final em painel com foto e os dois caminhos num card de vidro. **[v0.8.47, E85]:** a capa ganha o degradê da referência (azul e ciano no alto, marinho na base) e os painéis e cards que a referência tem em azul-marinho passam ao `azul-600` da seção 2 da Política de Qualidade, com texto branco; a linha do tempo passa ao branco, como na referência, e cada título, parágrafo e botão tem o mesmo número de linhas do texto correspondente da referência a 1440 px. **[v0.8.48, E86]:** a capa passa ao degradê vivo da referência em WebGL, empurrado pelo cursor (cores `capa-*`); títulos e parágrafos ganham o número de caracteres por linha da referência; o destaque dos títulos fica no azul da marca; os serviços ganham fotos do Magnific em cards de 520 px; a história vira quatro etapas com fio de progresso; e os setores viram a lista da referência, que troca foto e legenda sob o cursor. **[v0.8.49, E87]:** os botões voltam ao padrão do site e a capa ao tamanho das outras páginas (título em `hero-wide`, `lead` curto e dois botões). **[v0.8.50, E88]:** a página é refeita na estrutura de dez blocos do usuário; só a capa fica (ver E88). [v0.8.51, E89] Visual claro da referência Codify com o conteúdo da E88: branco e cinza-gelo, cards pastel, uma só faixa escura nas ações internas e CTA final claro próprio, exceção ao card final da E72. [v0.8.52, E90] Sem a seção Onde estamos; ações internas no painel azul da capa; selos do GPTW (Brasil e Minas) e da ISO 9001. [v0.8.53, E91] Capa centralizada: rótulo, título em duas linhas (a primeira maior), subtítulo mais estreito e dois botões, sem fio nem card de vidro. [v0.8.54, E92] Nossa história em cards neutros do mesmo tamanho, texto em duas linhas, sem nomes de soluções. [v0.8.55, E93] Avatares ilustrados na Cultura; Ações internas com título e texto lado a lado; Rumo em Movimento apresentado como o maior case interno. [v0.8.56, E94] Fotos reais do time nas fileiras das Ações internas. [v0.8.57, E95] Fotos reais no Rumo em Movimento, na forma orgânica e na galeria. [v0.8.58, E96] Produtos na blocagem da Home, nas cores da página, e botão "Confira nossos cases" no padrão oficial. [v0.8.59, E97] Produtos em 2 × 2 com o texto dos cards da Home e cabeçalho alinhado pela base. [v0.8.60, E98] Card final no padrão do site, com os pixels em movimento, sobre o fundo claro da página. [v0.8.61, E99] Nova foto na capa do Rumo em Movimento. [v0.8.62, E100] Fatos novos do Rumo em Movimento, card azul e troféu no GPTW e CTA azul-claro de volta, com botões no padrão da capa. [v0.8.63, E101] Avatares ilustrados nos círculos da última seção.

### 12.5 Case

Hero escuro (cliente, setor, até três métricas reais) → S16 corpo no escuro: contexto, desafio, solução, resultado → próximo case → S14.

**Páginas de case no menu Produtos [v0.8.64, E102]:** os cases sem produto próprio ganham página no modelo de produto (12.4): Telemedicina Veterinária, Agente de RH e Outsourcing de TI. Não há hub de cases por ora.

### 12.6 Blog: lista de artigos e artigo [v0.8.67, E105]

As duas páginas saem do gerador `.claude/fontes-paginas/blog/` (`modelo.mjs` + `gerar.mjs`), sobre a base da página Softwares e Aplicativos e com o card final do padrão do site (E72). Os artigos vêm do projeto `Artigos Linkedin - BLOG/output/`: o gerador lê só a seção `## ARTIGO` e as fontes; observações editoriais e linhas "Sustenta:" nunca vão ao site. Correção de texto se faz no arquivo do artigo (etapa 1) e a página é gerada de novo.

**Lista (`/blog/`) [v0.8.68, E106]:** estrutura da referência do usuário (frameworkdigital.com.br/blog), com a identidade da Rumo.

- Capa: painel arredondado (`radius-2xl`, a 16 px das bordas, 500 px de altura) com o degradê vivo da capa da página Sobre (E86); o gerador copia o script de `sobre/index.html`, então as duas capas mudam juntas. "BLOG DA RUMO" em caixa alta (`text-h1`) na margem esquerda do grid do site (a mesma do logo e do rodapé) e a frase em `text-lead`, com até 445 px e três linhas, encostada na margem direita; as bases dos dois na mesma linha.
- Corpo em `ink-50`: lista de artigos em uma coluna (imagem 14:9 em `radius-2xl` e, 10 px abaixo, cartão branco com tema e data em caixa alta e o título em `text-h3`, sem resumo), 60 px entre artigos, do mais novo ao mais antigo.
- Barra lateral fixa de 362 px, em cartões brancos: "Pesquise aqui" (busca em todos os artigos, no navegador), "Artigos recentes" (miniatura 80 × 80, data e título) e "Temas" (filtra a lista).
- Paginação de 5 em 5 (quadrados de 50 px, página atual preenchida), sempre visível no fim, mesmo com uma página só; as páginas seguintes saem em `/blog/pagina/N/`.
- Sem card final: a página termina na paginação e no rodapé (exceção à E72, pedido do usuário).
- Todo azul da página é o azul da marca (`rumo-500`), também no texto selecionado, por pedido do usuário, mesmo com contraste baixo em texto pequeno sobre branco.

**Artigo (`/blog/<slug>/`):**

- Cabeçalho escuro: "← Blog", tema, `h1` e resumo de margem a margem do grid (sem coluna estreita); linha com "Publicado em" (data do nome do arquivo do artigo), minutos de leitura (palavras ÷ 220) e compartilhar.
- Capa 16:9 na emenda entre o preto e o claro (metade em cada).
- Corpo claro de leitura (`data-tom="neutro"`, `data-surface="light"`), exceção às seções escuras do site aprovada pelo usuário para leitura longa. Texto na largura toda do grid. O índice "Neste artigo" fica no topo do corpo, recolhível (aberto no computador, fechado no celular), em três colunas numeradas, e nunca na lateral.
- No texto: `###` vira intertítulo com âncora no índice; parágrafo que abre com rótulo em negrito terminado em ":" vira destaque; listas, citações e tabelas no estilo do site; fotos, galerias e vídeos (arquivo próprio, YouTube sem cookies, Vimeo sem rastreio) com legenda, em `assets/blog/<slug>/`.
- Fontes numeradas no fim do texto.
- Compartilhar no topo e no fim: LinkedIn, Stories do Instagram (imagem 1080 × 1920 montada no navegador, com logo, capa, tema e título; no celular abre o compartilhamento, no computador baixa a imagem) e copiar link.
- Avaliação de 1 a 5 estrelas (um voto por navegador, média e total visíveis) e comentários (nome, e-mail não publicado, texto e aceite). Os dados ficam no Supabase, projeto `rumo-blog` (`supabase.sql`, chave pública no `modelo.mjs`); o comentário só aparece depois que alguém marca `aprovado` no Table Editor.
- Artigos relacionados (até três) → card final com o CTA do tema do artigo (Terceirização, IA, Softwares ou Infraestrutura).
- SEO: `canonical`, Open Graph com `capa-og.jpg` 1200 × 675 e dados estruturados `BlogPosting`.

**Artigo novo:** capa `capa.webp` 1600 × 900 e `capa-og.jpg` 1200 × 675 em `assets/blog/<slug>/`, uma entrada em `ARTIGOS` no `gerar.mjs` (slug, arquivo, tema, resumo, descrição da capa) e `node .claude/fontes-paginas/blog/gerar.mjs . "<pasta dos artigos>"`.

### 12.7 Sobre

S02 → S15 linha do tempo desde 1997 → missão, visão e valores → S09 cultura → ISO 9001 e GPTW → liderança (somente fotos reais) → S14.

### 12.8 Carreiras

S02 com foto real → cultura, DNA remoto e híbrido → Rumo Academy → GPTW → lista de vagas (cards simples com tag de modelo de trabalho) → S14 "Ver vagas".

---

## 13. Logotipo e selos no site

| Item | Regra |
|---|---|
| Arquivo | Somente arquivos oficiais de `Designer Gráfico/assets/logos/`. Exportar para o site como SVG otimizado, sem redesenhar |
| Versão no header (escuro) | Horizontal completa, versão principal (ciano + branco) ou branca |
| Versão em seção clara | Horizontal colorida |
| Altura | 28px a 32px no header desktop, mínimo 24px (manual 11.4) |
| Respiro | Altura do "R" em todos os lados (manual 11.3) |
| Favicon | Símbolo oficial (`SIMBOLO DO LOGO rumo.svg`) em 32px, 180px (Apple) e SVG |
| Proibido | Glow, contorno, sombra, gradiente, animação que deforme o logo, símbolo gigante solto como decoração. **Exceção [v0.8]:** na S19, o wordmark em vidro (2.8) tem letras com degradê prateado e o símbolo gira no eixo Y e se desloca como fio condutor dos serviços (E31) |
| Selos | ISO 9001 e GPTW pequenos, juntos, direto no fundo, sem caixa escura; preferencialmente no rodapé e na faixa de prova |

**[PENDENTE] Cor do logo:** os SVGs oficiais em `assets/logos/` usam `#05AAE2` (azul da identidade antiga), enquanto o manual define `#00ACE5`. A diferença é quase imperceptível, mas precisa de decisão: reexportar os arquivos oficiais com `#00ACE5` ou confirmar o `#05AAE2` como cor do logo. Até lá, o logo é usado exatamente como está no arquivo.

---

## 14. Conteúdo e microcopy

- **Tom:** consultivo, humano, sem "tecniquês" excessivo (`rumo-cowork/knowledge/rumo.md` 14.2). A copy do site é uma etapa à parte e segue a skill `copy-social-media` (`rumo-cowork/.claude/skills/copy-social-media/`) adaptada para web ou um briefing próprio.
- **CTA primário global:** "Agendar diagnóstico gratuito". Secundários: "Ver cases", "Conhecer serviços", "Falar com um especialista".
- **Evitar** "Saiba mais" e "Clique aqui". O rótulo diz o que acontece.
- **Números:** só os de `rumo-cowork/knowledge/rumo.md` seção 1.2, conferidos com a seção 16.3 antes de publicar. Para tempo de mercado, preferir **"desde 1997"**, que não vence (em 2026 já são 29 anos, e a base ainda diz "+28 anos").
- **Clientes e cases:** só com autorização para uso de nome e logo.
- **Travessão longo:** proibido em todo texto do site, inclusive `alt`, metadados e mensagens de erro.
- **Mensagens de sistema:** humanas e curtas ("Recebemos seu pedido. Um especialista responde em até 1 dia útil." somente se o prazo for real).

---

## 15. Acessibilidade e performance

### 15.1 Acessibilidade (WCAG 2.2 AA)

- Contraste AA em todo texto (tabela 2.4); 3:1 em bordas de componentes que precisam ser percebidas.
- Foco visível em todos os interativos; ordem de tabulação lógica; menus suspensos operáveis por teclado (Esc fecha).
- Áreas de toque de pelo menos 44px × 44px.
- `lang="pt-BR"`; um `h1` por página; títulos em ordem.
- Canvas 3D com `aria-hidden="true"` e o conteúdo equivalente em texto.
- Status e erro nunca só por cor (cor + ícone + texto, manual 5).
- Movimento reduzido respeitado (seção 9.6).
- `alt` descritivo em fotos reais; vazio em imagens decorativas.

### 15.2 Orçamento de performance

| Métrica | Meta |
|---|---|
| LCP | < 2,5s (4G) |
| CLS | < 0,1 |
| INP | < 200ms |
| Fontes pré-carregadas | 1 arquivo (Inter Variable) |
| Vídeo de fundo | ≤ 3MB, `webm`/`mp4`, mudo, com pôster |

Regras para o 3D:

- carregar o canvas **depois** do LCP (o título do hero é o LCP, nunca o canvas);
- `dpr` máximo de 1.5; pausar a renderização fora da tela;
- em mobile ou aparelho fraco, trocar o tempo real por vídeo ou imagem estática;
- imagens em AVIF ou WebP com `next/image`.

---

## 16. Tokens (CSS + Tailwind v4)

Os valores ficam em [`tokens.css`](tokens.css), importado por todas as páginas. É a única cópia técnica: as tabelas deste guia explicam o porquê de cada valor, e o verificador acusa quando uma cor de `tokens.css` não está documentada aqui.

**Na migração para Next.js + Tailwind v4 (`app/globals.css`):** importe `tokens.css`, troque o primeiro bloco `:root` (primitivas) por `@theme` e acrescente o mapeamento semântico:

```css
@theme inline {
  --color-bg:             var(--bg);
  --color-bg-sunken:      var(--bg-sunken);
  --color-surface:        var(--surface);
  --color-surface-raised: var(--surface-raised);
  --color-surface-tint:   var(--surface-tint);
  --color-line:           var(--border);
  --color-line-strong:    var(--border-strong);
  --color-fg:             var(--fg);
  --color-fg-muted:       var(--fg-muted);
  --color-fg-subtle:      var(--fg-subtle);
  --color-brand:          var(--brand);
  --color-brand-hover:    var(--brand-hover);
  --color-brand-pressed:  var(--brand-pressed);
  --color-brand-text:     var(--brand-text);
  --color-on-brand:       var(--on-brand);
  --color-accent:         var(--accent);
  --color-accent-text:    var(--accent-text);
  --color-on-accent:      var(--on-accent);
  --color-success:        var(--success);
  --color-error:          var(--error);
}
```

**Base de toda página:**

```css
body {
  background: var(--bg);
  color: var(--fg-muted);
  font-family: var(--font-sans);
  font-size: var(--text-body);
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}

[data-surface] {
  background:
    radial-gradient(120% 80% at 50% 0%, var(--bg-glow-from) 0%, var(--bg) 70%);
  color: var(--fg-muted);
}

:focus-visible {
  outline: 2px solid var(--focus-ring);
  outline-offset: 2px;
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 1ms !important;
    transition-duration: 200ms !important;
    scroll-behavior: auto !important;
  }
}
```

Uso no JSX: `bg-surface border border-line text-fg rounded-lg`, `text-h2 text-fg`, `text-label uppercase text-brand-text`, `bg-brand text-on-brand hover:bg-brand-hover`.

---

## 17. Biblioteca no Figma

A biblioteca está no arquivo do Figma citado no cabeçalho e espelha `tokens.css`. Mudanças aprovadas são aplicadas nos dois lados na mesma entrega.

### 17.1 Arquivo

`Rumo · Site · Design System`

| Página | Conteúdo |
|---|---|
| Capa | Capa e sumário |
| Guia de uso | Como usar o arquivo |
| 01 · Cores | Primitivas e semânticas |
| 02 · Tipografia | Escala e estilos de texto |
| 03 · Grid, espaço e forma | Grid, espaçamento, raios, profundidade |
| 04 · Ícones | Lucide 1.5px nos quatro tamanhos + regras |
| 05 · Imagem e efeitos | Grão, dot grid com spotlight, mapa da operação, rotas, HUD, luz direcional, borda acesa · Efeitos interativos |
| 06 · Movimento | Durações, curvas e padrões |
| 07 · Componentes | Um frame por componente, com variantes e estados |
| 08 · Seções | Seções da biblioteca montadas com componentes |
| 09 · Templates | Home · Desktop 1440 · v0.7 e propostas A, B e C |
| ⚙ Biblioteca | Componentes mestre |

### 17.2 Coleções de variáveis

| Coleção | Modos | Conteúdo |
|---|---|---|
| **Primitivas** | (nenhum) | `ink/*`, `rumo/*`, `ice/*`, `success/*`, `error/*`, `logo/*` (cores originais das tecnologias, seção 2.7) |
| **Tema** | Dark · Light | Todas as semânticas da seção 2.2 (`bg`, `surface`, `fg`, `brand`...), apontando para Primitivas |
| **Produto** | Rumo · PriceFleet · Sófi · Genial · SGAE · Telemedicina Veterinária | `accent`, `accent-text`, `on-accent` |
| **Dimensões** | (nenhum) | Espaçamento, raios, larguras de borda, tamanhos de ícone |
| **Tipografia** | Desktop · Mobile | Tamanhos dos níveis da escala (valores máximo e mínimo do `clamp`) |

### 17.3 Estilos

- **Texto:** um estilo por nível da escala (seção 3.3), em Inter, com `label` e `mono-micro` em Geist Mono.
- **Efeitos:** `elevation/2`, `elevation/3`, `shadow/sm`, `shadow/md`, `shadow/lg`, `focus-ring`, `glow/brand` (controle aceso), `Glow/Neon` e `Glow/Neon Strong` (containers neon, E28). Componentes de luz: `Light/Top Edge` e `Light/Rim`.
- **Componentes com variantes:** Botão (variante × tamanho × estado × tema), Input (estado × tema), Tag, Status, Cards (tipo × tema), Navegação (estado), Acordeão, Abas, Stat, Rodapé.

---

## 18. Evoluções propostas para o manual

Itens que mudam ou ampliam `rumo-cowork/Designer Gráfico/style/manual-de-design.md`. Todos foram aprovados e aplicados ao manual em 2026-10-23; a tabela fica como registro da origem de cada regra.

| # | Tema | Manual hoje | Proposta | Motivo |
|---|---|---|---|---|
| E01 | Neutros | 3 tons escuros | Escala `ink` de 11 tons (2.1) | Estados e camadas de interface; tons já usados nas peças aprovadas |
| E02 | Ciano | Um valor | Degraus de estado `rumo-400` a `rumo-800` + alfas | Hover, pressionado e texto no claro, sem virar paleta decorativa |
| E03 | Pesos de título | 600 a 800 | 600 (SemiBold) nos títulos, nada acima | Referência Lumora aprovada (v0.4) |
| E04 | Corpo | Mínimo cerca de 14px | Mínimo 16px | Legibilidade em tela e campos no iOS |
| E05 | Família no site | Satoshi e Poppins | Geist + Geist Mono; Satoshi e Poppins fora do site | Pedido do usuário (v0.4): mais encorpada e legível, referência Lumora |
| E06 | Mono | Nenhuma obrigatória | Geist Mono só na camada HUD, até 12px | Camada técnica aprovada nas capas HUD |
| E07 | Modo claro | Comunicações leves e Endomarketing | Também em seções de leitura do site (blog, cases, artigo) | Decisão do usuário: "dark com seções claras" |
| E08 | Funcionais | Só verde | Vermelho funcional de erro + versões para fundo claro | Formulários precisam de erro acessível |
| E09 | Legenda no claro | `#8C8C8C` | `#5B6B73` | `#8C8C8C` tem 3,4:1 e falha no AA |
| E10 | Texto no botão ciano | Branco 600+ permitido | Sempre `#050505` | Branco sobre ciano dá 2,6:1 |
| E11 | Links | Sem sublinhado como padrão | Sublinhado em texto corrido; sem sublinhado fora dele | Acessibilidade (pista além da cor) |
| E12 | Produtos | Submarcas não herdam regras | Acento de produto em escopo de página | Decisão do usuário: "Rumo + acento do produto" |
| E13 | Textura | Não citada | Grão obrigatório em toda superfície | Checklist de acabamento do usuário |
| E14 | Glow | Permitido, sutil (luz ciano desfocada) | Luz direcional com anatomia fonte branca → azul claro → ciano → queda (8.8); nunca círculo desfocado; nunca em logo, símbolo, ícone ou texto | Reprovação do símbolo com brilho e do glow em blob (v0.3) |
| E15 | Movimento | 0.4s a 0.75s | Tokens de 100ms a 1200ms + loops | Interface pede respostas rápidas; hero pede tempo cinematográfico |
| E16 | Raios | 6px a 12px | Escala 4 / 6 / 8 / 12 + 24 só no painel de seção | Precisão de componente |
| E17 | Ciano no título | De 1 a 3 palavras em ciano | Título em dois tons (fg + cinza frio); ciano fora do título | Benchmark aprovado (proposta 01) |
| E18 | Containers no Modo claro | Cartões brancos com borda | Containers tonais azul-gelo sem borda, ícone ciano em disco #0A1419 | Benchmark aprovado (proposta 07). No site, substituído pela E19 |
| E19 | Superfície do site [v0.5] | Dark com seções claras (E07) | Só o preto infinito; nenhuma seção clara no site. Modo claro segue valendo para endomarketing e comunicações leves | Usuário: a seção branca "distorceu muito a identidade visual" |
| E20 | Textura [v0.5] | Grão estático | Grão em movimento + linhas de varredura de 1px a cada 3px (2,5% a 3%) em toda a página (8.1 e 8.1b) | Referência Signal aprovada pelo usuário |
| E21 | Luz no cursor [v0.5] | Luz só da borda de topo | Spotlight que acompanha o cursor em x e y dentro dos containers, com a mesma anatomia de luz (8.8) | Pedido do usuário |
| E22 | CTA nos cards de serviço [v0.5] | Só o card principal tinha link | Todo card de serviço tem CTA (verbo + objeto), alinhado no pé; títulos alinhados entre cards | Pedido do usuário |
| E23 | Faixa de tecnologias [v0.5] | Logo wall só para clientes | Marquee com a stack logo abaixo do hero | Pedido do usuário |
| E24 | Avaliações do Google [v0.5] | Não previsto | Seção S17 com avaliações reais do perfil | Pedido do usuário |
| E25 | Perguntas frequentes na Home [v0.5] | FAQ só em páginas de serviço | Seção S13 na Home | Pedido do usuário |
| E26 | Governança [v0.6] | Valores repetidos no guia, no Figma e nas páginas | `tokens.css` como única cópia técnica, verificador automático e duas saídas para toda divergência (seção 0). Inclui o token `--grain-image`. A seção 16 passou a seguir a tabela 3.3 e o Figma | Pedido do usuário: toda alteração atrelada ao design system, com alerta de divergência |
| E27 | Home pela estratégia de posicionamento [v0.7] | Home com a IA em destaque, narrativa sticky e diferenciais; ciano em uma palavra do manifesto | Home reordenada pela estratégia de 2026-11-12: S18 Especialistas entra, S05 e S10 saem da Home, a frase final do manifesto fica em ciano e as provas viram faixa de Stat | Estratégia de posicionamento e revisão do roteiro pelo usuário: fluxo de leitura e mensagem comercial |
| E28 | Containers no preto com borda neon [v0.7] | Cards em grafite (#131416 a #0D0E0F) com borda acesa discreta | Cards em `ink-925` → `ink-950`, borda acesa em ciano nas quatro laterais (mais forte no topo) e halo ciano suave; no hover, borda e halo se intensificam. Quadros internos no `bg` | Pedido do usuário: containers "bem mais dark, preto escuro, com efeitos neon" |
| E29 | Logos da stack nas cores originais [v0.7] | Logos em cinza (#6B6B6B), monocromáticos | Logos maiores (32px) na cor oficial de cada marca, só na faixa de tecnologias (2.7) | Pedido do usuário |
| E30 | Manifesto travado com fundo ciano [v0.7] | Site 100% no preto; ciano como fundo chapado reprovado (1.5) | Na S03, no desktop, a seção trava e o fundo vai do preto ao ciano e volta ao preto; texto preto sobre o ciano e frase final em branco. Atenção: branco sobre ciano tem contraste de 2,6:1, abaixo do AA (seção 2.4) | Pedido do usuário: destacar só o conteúdo da seção com transição de cor de fundo |
| E31 | Símbolo em vidro como fio condutor [v0.8] | Logo só como arquivo oficial, sem degradê nem animação; 3D em tempo real só no hero (13 e 7.3) | Na S19, wordmark do arquivo do usuário (Plus Jakarta Sans e degradê prateado) e símbolo em vidro 3D que sai do wordmark, passa pela linha do tempo, desce entre os cards dos cinco serviços e para numa ampulheta de pixels antes das Avaliações, girando no eixo Y. A S18 sai da Home. Mudança de identidade: o manual de design precisa registrar a exceção | Pedido do usuário, com a Volg (volg.framer.website) como referência de movimento |
| E33 | Avatares ilustrados nas avaliações [v0.8] | Pessoas geradas não representam depoimentos (7.4) | Na S17, cada avaliador ganha um avatar vetorial colorido feito no Figma, claramente ilustrado e sem pretender retratar a pessoa; cards com borda em degradê neon azul no hover | Pedido do usuário |
| E34 | Botões em pílula e padronização da página [v0.8] | Botões com `radius-md` em três tamanhos; logos da stack em 32px | Botões em pílula num tamanho só (52px; 40px no menu e no verso dos cards); títulos de seção em `h2`, subtítulos em `lead`, espaçamento `section-y` entre as seções. Sai o formulário do Diagnóstico da Home: os CTAs levam à futura página de contato | Pedido do usuário |
| E35 | Base das imagens de serviço quase preta [v0.8] | Overlay sobre foto entre 40% e 70% (7.2) | Nos cards de serviço da S19, degradê preto de 0% no topo a 55% na metade, 88% a dois terços e 97% na base, para o título e o botão ficarem legíveis | Pedido do usuário: escurecer mais a parte inferior |
| E36 | Guia alinhado ao site publicado [v0.8.1] | Mega menu com card de destaque (10.5); vidro em três casos (5.5); navegação que se esconde ao rolar; rodapé com redes sociais; S18 em abas na Home | A versão oficial é a publicada em https://navarrovaz.github.io/rumo-solucoes-site/. O guia passa a descrever a navegação, o rodapé e o vidro como estão no ar; o painel de Serviços e Produtos fica em aberto; a S18 fica em revisão (só tipos de profissionais e níveis de senioridade); páginas novas exigem esboço aprovado antes de construir. O rascunho v0.9 (página de Outsourcing recusada) não entra no guia | Decisão do usuário em 2026-11-16 |
| E37 | Listas de Serviços e Produtos na navegação [v0.8.2] | Painel de Serviços e Produtos em aberto (E36) | Lista simples só com os nomes, aprovada pelo usuário em 2026-11-13 e estendida a Produtos; itens e endereços definidos pelo usuário. As subpáginas ainda não existem: os links apontam para os endereços do mapa (12.1). Na v0.8.3, só a Terceirização tem página; os demais itens apontam para a Home (E38). Na v0.8.4, Inteligência Artificial também tem página (E39) | Pedido do usuário em 2026-11-16 |
| E38 | Página de Terceirização publicada [v0.8.3] | Site só no ciano (2.3); nenhuma página de serviço; menu apontando para subpáginas que não existem (E37) | Primeira página de serviço (12.3). Cards de modelo de contratação pretos, cada um com um neon no lugar do ciano: ciano, verde `#3DDC97` e violeta `#9B8CFF` (2.9). Enxame de cursores que constrói a página (M19) e contorno neon que segue o cursor, sem loop contínuo (M20). Itens do menu sem página apontam para o card do serviço na Home (Software, Inteligência Artificial, Infraestrutura, Aplicativos Mobile) ou para a seção de serviços (produtos) até a subpágina existir | Pedido e aprovação do usuário em 2026-11-19 |
| E39 | Ferramentas de IA na faixa de tecnologias [v0.8.4] | Faixa `.tech` só com a stack da Home (2.7) | Três cores oficiais novas (Google Drive, Outlook, DeepSeek) e marcas de cor escura em branco, para a faixa de ferramentas no hero da página de Inteligência Artificial. Na mesma versão, as cores reais do WhatsApp para ilustrar conversas (2.10) e o loop do celular no card de destaque e a luz neon girando no agente aberto e os micropulos dos cards de área não selecionados como exceções à 9.5. A borda animada do card de área selecionado e do agente aberto troca o brilho externo e usa uma cor por área, com a trinca da 2.9 | Pedido do usuário em 2026-11-23 |
| E40 | Perguntas frequentes e faixa de tecnologias padronizadas [v0.8.5] | Cada página com o seu acordeão (Home em duas colunas com fios, IA em lista com fios) e faixa da Home solta de ponta a ponta | S13 no modelo da página de IA (cabeçalho à esquerda, lista de ponta a ponta com fios) em todas as páginas e S10b em bloco escuro com células e divisórias, igual ao hero da página de IA | Pedido do usuário em 2026-11-24 |
| E41 | Demonstração da página de IA [v0.8.6] | WhatsApp só dentro de um celular ilustrado, num card de degradê ciano (2.10); nenhum card branco sobre o preto (1.5) | Card dark com o WhatsApp Web em tela cheia (mockup fiel, 7.5) e, em sequência, o RD Station CRM com o cursor do agente operando o funil; tokens `rd-*` (2.11) | Pedido do usuário em 2026-11-24: destacar a demonstração num card dark e mostrar a IA mexendo no CRM; integração com a RD Station confirmada por ele |
| E42 | Menu de Serviços com quatro itens [v0.8.7] | Cinco itens, com Software e Aplicativos Mobile separados (E37) | "Softwares e Aplicativos" num item só, apontando para o card de software da Home até a subpágina existir; "Aplicativos Mobile" sai do menu (desktop e celular). No rodapé, "Desenvolvimento de software" e "Desenvolvimento de aplicativos" também viram "Softwares e Aplicativos" | Pedido do usuário em 2026-11-25 |
| E43 | Retrato no hero de Softwares e Aplicativos [v0.8.8] | Fotos de desenvolvimento sem olhar para a câmera; sorriso posado na lista "Evitar" (7.2) | Retrato real de colaborador, autorizado, olhando para a câmera, à esquerda do hero (estrutura do wild-hours-611915.framer.app espelhada), com código revelado sob o cursor | Pedido do usuário em 2026-11-26; colaborador real confirmado por ele |
| E44 | Título de hero em linha larga [v0.8.9] | Título de página interna em `h1` (64px), que não cabe em duas linhas quando a primeira tem 43 caracteres | Token `hero-wide` (60px em 1440) para o título do hero de Softwares e Aplicativos fechar em duas linhas, a primeira terminando no fim do texto paralelo, com a última palavra em azul, como no getsluice.framer.website | Pedido do usuário em 2026-11-29 (saída B) |
| E45 | Página Softwares e Aplicativos com demonstrações animadas e segmentos [v0.8.10] | Demonstrações limitadas a WhatsApp/RD Station na página de IA (`wa-*`, `rd-*`, E41) | Tokens `dm-*` (2.12) para os 3 cards dark animados em código (Aplicativos, Integração e Sustentação com wireframes SaaS clean, jornada com desprendimento 1:1 em scroll e seções dedicadas alternadas) e para o slider colorido de 12 segmentos atendidos no hero | Pedido do usuário em 2026-11-29 (saída B) |
| E46 | Títulos em peso 500 [v0.8.11] | Display, H1, H2 e H3 em 600 (SemiBold), com espaçamento de -0,035em a -0,03em | Títulos em 500 (Medium) e espaçamento de -0,04em no display, h1, hero-wide e h2, iguais aos títulos da página Softwares e Aplicativos. A regra base dos títulos lê os tokens de h1, então vale para todas as páginas | Pedido do usuário em 2026-11-30 (saída B): padronizar o site pela tipografia da página de Softwares |
| E47 | Home mais curta [v0.8.12] | Hero seguido da faixa de tecnologias (S10b) e do manifesto "Por que existimos" (S03), que travava a seção e pintava o fundo de ciano | Hero seguido direto da S19 (marca em vidro, história e serviços), com o wordmark perto do topo da seção; os links "Sobre" caem no começo da S19 | Pedido do usuário em 2026-11-30 (saída B) |
| E48 | Hero da Home com azul no título e nos serviços [v0.8.13] | Título em dois tons (2ª frase em `heading-secondary`); ciano só em ação, ícone, rota e frase final do manifesto | Título do hero da Home com "Seu time de TI," em `brand-text` e "sem complicações." em `fg`; no subtítulo, os quatro serviços em `brand-text`; rede do fundo mais rápida, com balões de serviço (uma cor por serviço: ciano, violeta, rosa, verde e âmbar) quando um pulso chega a um hub | Pedido do usuário em 2026-11-30 (saída B): deixar claros os serviços oferecidos, com foco na terceirização |
| E49 | Card claro "Quem somos" [v0.8.14] | Nenhum card branco sobre o preto (1.5); site inteiro no preto, sem seção clara (E19); sem itálico | Na nova Home, logo abaixo da faixa de stack, um card claro com raio de painel: rótulo "Quem somos", título "Sobre a" + "*Rumo*" (Geist itálico 600) à esquerda; dois parágrafos da história e o link "Conheça nossos serviços" à direita | Pedido do usuário em 2026-12-09 (saída B), com referência de card branco: a versão escura, só em texto, não agradou |
| E50 | Ícones coloridos nos cards de Serviços [v0.8.15] | Site só no ciano fora dos cards de contratação e das áreas de agentes (2.9) | Na nova Home, cada um dos 6 cards de Serviços tem o ícone numa cor própria (ciano, verde neon, âmbar, índigo, violeta neon e verde-azulado), por decisão do usuário, para distinguir os serviços à primeira vista. Só o traço do ícone muda; as cores vêm dos tokens existentes e cores parecidas não ficam vizinhas na grade 3 × 2. Publicada em 2026-12-11 (v0.8.24) |
| E51 | Títulos em cinza e azul da marca [v0.8.16] | Título em dois tons, `fg` e `heading-secondary`; o ciano não entra no título (1.5, item 3, e E17) | Na nova Home, os H2 do fundo escuro ficam num degradê radial na diagonal, de `ink-0` (alto, à esquerda) a `ink-500` (embaixo, à direita), calculado na caixa de cada título, com o trecho mais importante em `brand-text` sólido. No card claro Quem somos, `ice-500` sólido com destaque em `rumo-600`. Tentativas anteriores no mesmo dia: branco e azul (branco demais, sem hierarquia entre texto e título) e cinza sólido e azul | Pedido do usuário em 2026-12-10 (saída B): testar na Home a padronização dos títulos em cinza e azul antes de levá-la ao site inteiro. Promovida a regra do site na v0.8.17 (E52) |
---
| E52 | Títulos em degradê e azul no site inteiro [v0.8.17] | Título em dois tons, `fg` e `heading-secondary`, sem ciano (E17, 1.5 item 3) e sem degradê dentro de letras (3.4) | Display, H1 e H2 em `heading-gradient` (novo token: radial na diagonal de `ink-0` a `ink-500`) com o trecho principal em `brand-text` sólido; em superfície clara, `fg` sólido. Aplicada na nova Home; as páginas publicadas (Home atual, Terceirização, IA, Softwares e Aplicativos) ainda usam `.tone` ou `.ac` e aguardam a migração | Pedido do usuário em 2026-12-10 (saída B), depois do teste E51 aprovado: padronizar todos os títulos do site com o degradê e o azul |
| E53 | Símbolo em vidro 3D em Diferenciais [v0.8.18] | Wordmark em vidro (letras e símbolo) só na S19 (2.8, E31) | Na nova Home, que não tem a S19, a seção Diferenciais perde o título e o top title e ganha a grade dos três cards de baixo: o símbolo em vidro 3D (WebGL, sem as letras) fica sobre o card ISO e o card dos selos vai do início do GPTW ao fim do Microsoft. O símbolo gira 360° em 40 s; parado com movimento reduzido; oculto abaixo de 961px | Pedido do usuário em 2026-12-10 (saída B). Substituída pela E54 antes de publicar |
| E54 | Diferenciais pela referência e quadros dos selos em preto puro [v0.8.19] | Fundo nunca chapado (1.4), sem preto puro encostado no branco e sem selo em caixa escura (1.5); escala escura começava em `ink-950`; símbolo em vidro na seção (E53) | Título à esquerda em degradê e azul; três quadros contornados (`border-strong`, `radius-lg`, 280px) em `ink-1000` (#000000, novo token), com a pílula mono "Certificação" ou "Parceria" no canto e o selo de 168px no centro (o Microsoft Partner é o SVG oficial enviado pelo usuário); embaixo, os três cards com ícone. Saem o símbolo em vidro, a luz girando na borda e o rótulo mono | Pedido do usuário em 2026-12-11 (saída B). Publicada em 2026-12-11 (v0.8.24) |
| E55 | Nova Home em preto puro no lugar de #050505 [v0.8.20] | Fundo base `ink-950` (#050505) em todas as páginas; preto puro só nos quadros dos selos (E54) | Na nova Home, `<html data-fundo="preto-puro">` ativa o escopo de `tokens.css` em que `ink-950` e `bg` valem `ink-1000` (#000000): fundo, hero, menu, rodapé, faixa de profissionais, fim do degradê dos cards (`ink-925` → preto) e texto sobre o ciano (`on-brand`). Os véus e sombras escritos com transparência (`rgba(5,5,5,…)`) passam a `rgba(0,0,0,…)` no montador da página. Os quadros dos selos ficam da cor da página e se separam pelo contorno | Pedido do usuário em 2026-12-11 (saída B), só na nova Home. Publicada em 2026-12-11 (v0.8.24) |
| E56 | Borda animada nos quadros dos selos [v0.8.21] | Nada de loop chamativo perto de texto de leitura (9) | Nos três quadros dos selos da nova Home, a luz ciano da S19 (cônica de `rumo-600` a `light-core`) gira pela borda em loop, `dur-cinematic` × 3 por volta, com os quadros defasados em um terço de volta; parada com movimento reduzido. Na mesma entrega, "Empresas que confiam na Rumo" deixa a grade de retângulos e vira o slider da faixa de profissionais do hero (bloco escuro, divisórias, bordas esmaecidas, 44 s por volta, pausa sob o cursor), com os logos em cinza que acendem sob o cursor, como manda a M09 | Pedido do usuário em 2026-12-11 (saída B para a borda; logos mantidos em cinza por escolha dele). Publicada em 2026-12-11 (v0.8.24) |
| E57 | Produtos da nova Home e peça do SGAE [v0.8.22] | Produtos PriceFleet, Genial e Telemedicina Veterinária, todos com tela desenhada em código; nada de painel claro no preto (1.5), pessoa de IA (7.4) ou moldura 3D (7.5) | Produtos passam a PriceFleet, SGAE e DataCar (este no card largo, com os fatos enviados pelo usuário e o link para datacarnavigator.com.br). No card do SGAE, a tela desenhada dá lugar à peça clara do produto (`assets/produtos/sgae-cobertura.webp`, 1920 × 1080), em 320px de altura, cantos `radius-lg` e borda `border`: leiturista em ilustração 3D, ícone do SGAE e o app de leitura num celular inclinado | Pedido do usuário em 2026-12-11 (saída B). Publicada em 2026-12-11 (v0.8.24). O usuário confirmou que os nomes na tela do celular são fictícios |
| E58 | Peça do DataCar no card de produtos [v0.8.23] | Pessoas só em foto real da Rumo (7.1), tratamento dark e nada de sorriso posado (7.2), sem laranja (2.1) | No card largo do DataCar, o painel desenhado dá lugar à peça do produto (`assets/produtos/datacar-precificacao.webp`, 1098 × 644), inteira na proporção dela, cantos `radius-lg` e borda `border`: modelo sorrindo, logo e destaques no laranja do DataCar e a frase "Simplifique toda a análise de precificação dos veículos da sua frota, com base em anúncios da internet" | Pedido do usuário em 2026-12-11 (saída B). Publicada em 2026-12-11 (v0.8.24). O usuário confirmou a licença da foto, e também a da foto de concessionária do card do PriceFleet, que recebe o tratamento dark da 7.2 |
| E59 | Faixa de perfis e gravata de pixels na Home [v0.8.24] | Paleta `dm-*` só nas demonstrações de Softwares e nos balões da rede do hero (2.12, E48); faixa de pixels em gravata só no hero e na chamada final de Softwares; nada de loop chamativo perto de texto de leitura (9) | Na Home publicada, a faixa logo abaixo do hero (slider da stack, 56 s, divisórias) mostra os 16 perfis profissionais da base (5.1), cada um com um emblema `dm-*`. Atrás do card claro "Quem somos", a mesma faixa de pixels em gravata do hero de Softwares (ciano `brand`, pausa fora da tela, quadro parado com movimento reduzido): o centro estreito fica escondido pelo card e só as pontas aparecem dos lados | Pedido do usuário em 2026-12-09 (perfis) e 2026-12-11 (gravata), aprovados na publicação da nova Home em 2026-12-11 |
| E60 | Seções da nova Home na biblioteca e peso 300 nos Desafios [v0.8.24] | Biblioteca de S01 a S23 (11); pesos 400, 500 e 600 (3.2) | Entram na biblioteca as seções S24 (faixa de perfis), S25 (Quem somos), S26 (Desafios), S27 (Serviços em grade), S28 (Certificações e parcerias), S29 (Tradição no setor financeiro) e S30 (Produtos próprios), como estão na Home publicada. Os números da lista de Desafios (`.ds-n`) ficam em Geist 300; o verificador aceita o 300 só nesse seletor | Escolha do usuário em 2026-12-11 (saída B nas duas), ao publicar a nova Home, depois que o verificador acusou as seções sem código e o peso 300 |
| E61 | Mapa de rede vivo com HUD no hero de página interna [v0.8.25] | Mapa de rede vivo, relógio, metadados e contador só no hero da Home (S01); S02 com dot grid ou foto com fade (11) | No hero da página de Infraestrutura e Cibersegurança, pela referência do usuário (sympathetic-architecture-950945.framer.app, "Signal"): rede de infraestrutura em canvas com centros rotulados em mono (nomes ilustrativos), folhas por tipo (servidor, nuvem, rede, estação) e pacotes em `brand`; metadados ilustrativos em cima à esquerda, relógio de Brasília e legenda em cima à direita; contador "70.000+ demandas técnicas entregues" com a taxa de erro abaixo de 2% (base 1.2); a cada 9 s, ou pelo botão "Ver um incidente resolvido", um centro acende em `error` e o card "Resolvido" aparece em ciano (o verde `success` fica para status real). Pausa fora da tela; com movimento reduzido, quadro parado | Pedido do usuário em 2026-12-11 (saída B). Recusada pelo usuário no mesmo dia; substituída pela E62, não publicada |
| E62 | Fios que convergem no símbolo no hero de página interna [v0.8.26] | S02 com dot grid ou foto com fade (11); mapa de rede vivo com HUD da E61 | No hero da página de Infraestrutura e Cibersegurança, pela referência do usuário (starks.framer.ai): composição centralizada (11, alinhamento: hero curto), com a diagramação da referência em 1440 (centro do símbolo a 405px do topo, título em `h1` com duas linhas, a primeira com uma palavra a mais que a da referência, parágrafo `lead` de 684px em duas linhas, botões 36px abaixo, sem rótulo); o círculo do símbolo com 95px (maior que os 76px da referência, a pedido do usuário) e o centro a 405px do topo, com o texto no tamanho da referência, símbolo da Rumo num disco `bg-sunken` com aro em `brand` que gira; fios finos em `border-strong` a 55% de opacidade, que desfocam e esmaecem perto do menu, saem dele até a base do logo e de cada item do menu, até as laterais (retas que dobram para cima e para baixo nas bordas de uma moldura de 1440px centrada, como na referência, e não nas bordas da janela) e, descendo por trás do título, até os dois botões; como na referência, uma onda solta ao mesmo tempo um traço de luz em `brand` (20% do fio, com brilho) em todos os fios, do símbolo até as pontas, a cada 3,2 s e na hora ao clicar no símbolo, que acende; grade de linhas no fundo como na referência, com quadrados de 37,5px presos à moldura de 1440px centrada no símbolo, em `border` a 20% de opacidade, o mínimo para não competir com o texto (retirada e depois devolvida a pedido do usuário). O degradê de quatro cores da referência vira só o ciano da marca (2.1). Pausa fora da tela; com movimento reduzido, fios parados | Pedido do usuário em 2026-12-11, depois de recusar a E61. Local, em avaliação. Subtítulo do hero na diagramação da referência: 684px, 2 linhas (a 1ª cheia, a 2ª mais curta), 20/30px com tracking de -0,03em (exceção a 3.3, `lead`). Substituída pela E65 em 2026-12-11 |
| E63 | Família Inter no site [v0.8.27] | Geist em títulos, corpo e interface (3.1, E05) | **Inter** (400, 500 e 600, itálico 600 só no card "Quem somos") no lugar da Geist em todas as páginas, pelo token `--font-sans`; Geist Mono continua nos rótulos e no HUD. Escala, pesos e espaçamentos não mudam | Pedido do usuário depois de ver a página de Infraestrutura numa cópia de teste com a tipografia da referência do hero (starks.framer.ai). Muda a identidade: `style/manual-de-design.md` também precisa ser atualizado |
| E64 | Foto no lugar do bloco grande do Starks [v0.8.28] | Faixa de perfis e tecnologias abaixo do hero (S10b); foto real da Rumo, com fade radial, nunca em caixa rígida sem motivo (7.1, 7.2) | Na página de Infraestrutura e Cibersegurança, a faixa sai e entra, dentro do hero, um retângulo com a foto escolhida pelo usuário: 180px abaixo dos botões, na largura do grid, proporção 1260 × 670 da referência (4:3 no celular), `radius-panel`, contorno em `border`, sobre a grade e entre as linhas laterais, que param 682px abaixo do centro do símbolo como no Starks | Pedido do usuário: seguir a blocagem da referência (starks.framer.ai), trocando o bloco do produto pela foto. Substituída pela E65 em 2026-12-11: a foto passou para o fundo do hero |
| E65 | Foto de fundo no hero da página de Infraestrutura [v0.8.29] | Pessoas só em foto real da Rumo (7.1); foto de banco de imagem só no retângulo abaixo do hero (E64); hero da página com os fios da E62 | Na página de Infraestrutura e Cibersegurança, o hero volta ao S02 com foto e fade (11), na composição do hero com foto de Softwares (7.2): a foto do retângulo da E64, espelhada para que o código das telas leia certo, ocupa o hero abaixo do menu (como no hero da Home), ancorada embaixo e à direita, com a pessoa à direita, e se dissolve no preto à esquerda e na base; texto embaixo, à esquerda, longe do rosto e do tablet: rótulo mono com o ícone 3 × 3 ("Infraestrutura e cibersegurança"), `h1` em três linhas em degradê e azul, `lead` padrão em até 26em (fim da exceção a 3.3 da E62) e os dois botões `lg`; marcas nos cantos, como nos heros da Home e de Softwares; a foto entra com fade e leve zoom (1,04 → 1) em `dur-cinematic`. Até 1100px, como na Home, a foto vai para cima e o texto desce para baixo dela. Saem o símbolo, os fios, a onda, a grade e as linhas laterais (E62) e o retângulo da foto (E64) | Pedido do usuário em 2026-12-11 ("utilize esta foto de fundo, aplique um overlay gradiente e componha uma capa bem diagramada"), depois de recusar uma versão com três fotos no topo. Recusada pelo usuário em 2026-12-11 ("Não gostei"); substituída pela E66 |
| E66 | Hero na referência Cartesia com a diagramação do Starks [v0.8.30] | Faixa de pixels só no hero e na chamada final de Softwares e atrás do card "Quem somos" da Home (E59); ciano só aponta, sem bloco de ciano chapado (2.9, 20); foto de banco de imagem no fundo do hero (E65) | Na página de Infraestrutura e Cibersegurança, pela referência do usuário (cartesia.ai), com a diagramação do hero da E62 (texto centrado, `h1` em duas linhas, subtítulo de 684px em duas linhas, botões 36px abaixo): moldura de linhas em `border` nas bordas do conteúdo, alinhadas ao logo e ao botão do menu, com a linha de cima logo abaixo do menu; rótulo mono no lugar do símbolo; 96px abaixo dos botões, a foto num card de 80% da moldura (1260 × 670; 4:3 no celular) sobre uma faixa de pixels em degraus, que começa 40px abaixo do topo do card e passa 48px da base: linhas de blocos de comprimentos variados em degradê de ciano dos tokens (`ice-300` claro à esquerda, `rumo-800` no centro coberto pelo card, `rumo-500` e `rumo-400` vivos à direita), topo recortado em degraus, desenho parado (sem loop); fecha com uma faixa de riscas de 56px e uma linha de ponta a ponta. Saem o símbolo, os fios, a onda e a grade da E62. O verde da referência vira o ciano da marca | Pedido do usuário em 2026-12-11 ("crie uma versão baseada nesta referência; utilize a versão anterior para a diagramação"), depois de recusar a E65. Local, em avaliação. A foto do card saiu na E67 |
| E67 | Painel dos serviços no card do hero de Infraestrutura [v0.8.31] | Foto no card sobre a faixa de pixels (E66); nada de loop chamativo perto de texto de leitura (9.5) | No card do hero da página de Infraestrutura e Cibersegurança, no lugar da foto, um painel como o card da referência (cartesia.ai): fundo `surface` com contorno `border-strong` e `radius-xs`; em cima, a frase do serviço em `lead`, com a marcação `<servico="…" />` e os termos entre colchetes em destaque (`brand-text` sobre `surface-tint`, contorno ciano); no meio, as seis abas dos serviços da S27 com os ícones da seção (Suporte técnico, Acessos e segurança, Nuvem, Servidores, Redes e Wi-Fi, Cibersegurança), a ativa sublinhada em `brand`; embaixo, depois de uma divisória, "Especialistas sob demanda, por hora ou por projeto" com um ponto `brand` e o botão secundário "Ver soluções", que leva à S27. A frase é digitada ao trocar de aba e o painel passa sozinho pelos serviços (exceção em 9.5); setas do teclado trocam as abas. Frases tiradas dos fatos da S27 e da seção "Por que a Rumo" (base 5.3 e 5.5) | Pedido do usuário em 2026-12-11 ("ao invés da fotografia, utilize um elemento visual como o da referência destacando todos os serviços de infra que oferecemos"). Recusada pelo usuário em 2026-12-11; a faixa de pixels foi aprovada e salva no Figma (BG/Pixel Steps). Substituída pela E68 |
| E68 | Infraestrutura refeita na identidade das páginas publicadas [v0.8.32] | Hero centrado com moldura de linhas e card sobre a faixa de pixels (E66, E67); pessoas só em foto real da Rumo (7.1); página só em preto e cinza com detalhes em azul | A página de Infraestrutura e Cibersegurança passa a vender tudo o que a Rumo faz em infraestrutura e segurança, com monitoramento em tempo real, na blocagem padrão do site: hero dividido (S02, texto à esquerda e foto do suporte num card sobre a faixa de pixels em degraus, com o selo "NOC ativo · 24/7/365" e ponto `neon-green` pulsando); faixa escura de tecnologias com divisórias (S10b, como a da Home); card claro do "Quem somos" da Home (S25) com o papel da infraestrutura; seis serviços com ícones coloridos (S27: ciano, `dm-indigo`, `neon-green`, `dm-teal`, `neon-violet`, `dm-rose`) ao lado de uma foto alta; monitoramento com foto larga do NOC e painel ilustrativo de status em verde com uma linha de atividade que corre devagar e pausa fora da tela; cibersegurança com foto e quatro frentes com ícones em `dm-amber` (a cor da cibersegurança na Home); como funciona com números grandes em degradê; números e selos ISO 9001 e Microsoft Partner em quadros `ink-1000` (S28); FAQ (S13) e chamada final com a faixa de pixels. Fotos do Magnific (exceção em 7.2). Sai a frase "com especialistas só quando precisa" | Pedido do usuário em 2026-12-11: página compatível com a identidade visual já publicada, sem copiar a diagramação do hero da Home, com fotos reais escuras e azuis e cores além do azul. Esboço aprovado em 2026-12-11. Avaliada pelo usuário em 2026-12-11: monitoramento, cibersegurança e como funciona aprovados; hero, card claro e "Por que a Rumo" recusados; revista na E69 |
| E69 | Infraestrutura com diagramações variadas [v0.8.33] | Hero dividido com foto num card (E68); faixa de tecnologias; card claro copiado do "Quem somos" da Home; seções seguidas com título à esquerda e parágrafo à direita | Hero em bento (escolhido entre três caminhos do esboço): foto do suporte em duas linhas, bloco do NOC 24/7/365 com brilho e contorno `neon-green`, bloco claro (`ice-0` a `ice-50`) com o diagnóstico gratuito e seta em `brand`, e um bloco largo com a faixa de pixels em degraus. A faixa abaixo do hero lista serviços (help desk, controle de acesso, nuvem, servidores, redes, bancos de dados, monitoramento 24/7, pentest, hardening, firewall), cada um com o ícone na cor da S27 e o texto em `fg`. O card claro dá lugar a um manifesto centrado de largura total (S03) que acende palavra por palavra com a rolagem, a segunda frase em `brand-text`. Na S27, título e parágrafo empilhados nas colunas 5 a 12 e a foto nas colunas 1 a 4, do título até o fim dos cards. "Por que a Rumo" (números e selos) dá lugar a "Quem cuida do seu ambiente" (S24): cabeçalho centrado, os quatro perfis de infraestrutura da base com ícones coloridos e o modelo de atendimento em pílulas com check `neon-green`; as duas perguntas do FAQ sobre contrato e atendimento saem para não repetir | Pedido do usuário em 2026-12-11: hero "não ficou legal", faixa colorida com serviços, card claro parecia cópia da Home, conteúdo de "Por que a Rumo" pouco pertinente e seções com a mesma diagramação ("impressão de ctrl c ctrl v"). Esboço aprovado com o hero na opção 2 (bento). Local, em avaliação; o hero em bento foi substituído na E70 |
| E70 | Hero da Infraestrutura com foto inteira [v0.8.34] | Hero em bento (E69): foto, bloco do NOC, bloco do diagnóstico e faixa de pixels nas colunas 7 a 12 | A foto enviada pelo usuário (dupla de especialistas de perfil diante dos monitores, luz azul) ocupa o hero inteiro, até 920 px de altura, por trás do menu, em `assets/infraestrutura/hero.webp` (2000 × 1125). Overlay `#050505` da esquerda (85% a 0) e da base (até o `--bg`), dentro de 7.2. Texto nas colunas 1 a 6, centrado na altura, com o botão "Solicitar diagnóstico gratuito", "Ver serviços" e o selo "NOC ativo · 24/7/365" com o ponto verde. No celular, o texto desce para a base e o overlay sobe da base. As demais seções da E69 continuam | Pedido do usuário em 2026-12-11: "troque para esta fotografia ocupando a hero completa". Local, em avaliação; a blocagem do texto mudou na E71 |
| E71 | Blocagem do hero da Infraestrutura com card branco [v0.8.35] | Texto centrado na altura, nas colunas 1 a 6, com o selo "NOC ativo · 24/7/365" | Texto e botões ("Fale com um especialista" e "Ver serviços") alinhados à base, nas colunas 1 a 7. Nas colunas 9 a 12, também na base, um card branco clicável com três ícones de serviços (suporte, nuvem, firewall) sobrepostos como avatares mais uma pílula "+7" em `brand`, o título "Diagnóstico gratuito da sua infraestrutura." e um texto curto. O selo do NOC sai: o título já diz "monitorada 24 horas por dia". No celular, a foto ocupa o alto e o texto vem embaixo dela, seguido do card | Referência enviada pelo usuário em 2026-12-11 (hero de escritório de advocacia: texto e botões à esquerda, card branco à direita). Local, em avaliação |
| E72 | Padrão do site em todas as páginas [v0.8.36] | Cada página com o seu botão, fundo, cor de título, rótulo de topo e última seção | (1) Botões de CTA no formato do hero da Home, com a luz da borda em loop: **desfeito** no mesmo dia a pedido do usuário. (2) Fundo preto puro da Home (`data-fundo="preto-puro"`, E55) em todas as páginas. (3) `h1` e `h2` em `heading-gradient` intercalado com `brand-text`, inclusive o hero da Home; `.tone` passa a azul, e "Perguntas frequentes" e "Como trabalhamos" ganham a parte azul. (4) Top headline: a pílula da Terceirização foi desfeita no mesmo dia; o usuário esclareceu que o modelo é o rótulo da página de IA, bolinha azul e texto em caixa alta, sem retângulo arredondado, e ele passa a valer em todas as páginas. (5) Última seção com o card da página de IA (ampulheta de pixels, grade de pontos, dois botões), na Home, Infraestrutura, Softwares e IA, onde o card passa para depois do FAQ; a Terceirização mantém o formulário. Tudo sai de `.claude/fontes-paginas/padrao/padrao.mjs`, chamado pelos geradores da Home e da Infraestrutura e aplicado direto nas páginas de IA, Softwares e Terceirização | Pedido do usuário em 2026-12-13: "elementos do site que estão se apresentando em formatos diferentes nas páginas". Local, em avaliação |
| E73 | Primeira página de produto: PriceFleet [v0.8.37] | Modelo de produto da seção 12.4 (hero, bento de recursos, integrações, case) e "tudo no preto" (8.10 e E19: sem superfícies claras desde a v0.5) | A página segue a blocagem, os textos e as imagens da página do PriceFleet no portfólio de cases, inclusive a alternância de fundos: faixas brancas e cinza (`data-surface="light"`) entre as pretas. Exceção restrita às páginas de produto (`produtos/`); serviços e Home continuam só no preto, e o verificador só aceita superfície clara em `produtos/`. Tom neutro nas faixas claras (tokens.css seção 4, `data-tom="neutro"`): branco e cinzas sem o gelo azulado e títulos 100% pretos; cinzas claros novos `ink-50` a `ink-300` e `ink-550`. No preto vale o padrão do site: botões com a luz na borda (`btn-luz`), trechos destacados e top headline em ciano, card final igual ao das outras páginas e números de tópico em azul. Sem o verde do produto, que o usuário recusou. Hero sem trilha de navegação, com a diagramação original (foto nas colunas 1 a 6, texto nas 8 a 12, título em `text-h2`); o título foi encurtado para caber em 3 linhas ("Precificação inteligente que maximiza a rentabilidade de frotas."), e a foto tem traçado preto de 4px por dentro da borda. Fatos novos (stack, wizard, valor residual, alçadas e os resultados 90%, 100% e 23%) confirmados pelo usuário e registrados em rumo.md 6.1 e 12.5. O workflow do Pages passa a publicar `produtos/` | Pedido do usuário em 2026-12-13 ("mesma blocagem, com variação de background para branco"; "não quero usar azul nesta página e nem o background gélido"; depois, azul liberado no preto e títulos 100% pretos no branco). Aprovada em 2026-12-13 como modelo padrão das páginas de produto (12.4) |
| E74 | Página do SGAE e gerador comum das páginas de produto [v0.8.38] | Gerador próprio por página de produto | A página do SGAE segue o modelo 12.4 com o conteúdo, as imagens e a ordem da página do SGAE no portfólio de cases. O gerador do PriceFleet virou o módulo comum `produto/modelo.mjs`; a página do PriceFleet sai igual. Mockups de aparelho entram sem a barra do navegador. Menu, rodapé e o botão do card da Home ("Conhecer o SGAE") apontam para a página. Fatos e autorização para citar AMSJA e VESAN confirmados pelo usuário e registrados em rumo.md 6.4, 12.5 e 16.3 | Pedido do usuário em 2026-12-13. Aprovada e publicada em 2026-12-13 |
| E75 | Página do DataCar Navigator [v0.8.39] | Menu, rodapé e card da Home levavam à Home ou ao site do produto | A página do DataCar segue o modelo 12.4 com o conteúdo, as imagens e a ordem da página do DataCar no portfólio de cases. Menu, rodapé e o botão "Conhecer o DataCar" do card da Home apontam para a página. Detalhes, API e resultados confirmados pelo usuário e registrados em rumo.md 6.6 e 12.5 | Pedido do usuário em 2026-12-13. Aprovada e publicada em 2026-12-13 |
| E76 | Ícones coloridos em "Por que a Rumo" (Terceirização) [v0.8.40] | Ícones em ciano num círculo escuro, preenchido só no hover | O usuário pediu os ícones em cores diferentes e no círculo das Áreas de atuação da página de IA, e escolheu a saída B. O círculo preenchido com anel e brilho ficou poluído; ficou o tratamento dos ícones de Serviços da Home (fundo escuro e só o traço colorido). A paleta é a mesma de lá (2.9), sem vermelho | Aprovada e publicada em 2026-12-13 |
| E77 | Política de Qualidade com faixas claras [v0.8.41] | Tom neutro das faixas claras (branco `ink-0`, cinza `ink-50`, títulos pretos) só nas páginas de produto (E73) | O usuário pediu a composição exata da página do site antigo (hero com foto, faixa "Com a Rumo", cinco princípios em cards, missão, fotos com o tempo de mercado e logos de clientes) e a variação de cores das páginas de produto: preto, branco e cinza no lugar das faixas azuis. Onde faltam fotos, um espaço demarcado no tamanho da foto | Pedida pelo usuário em 2026-12-14; publicada em 2026-12-14 |
| E78 | Faixas azuis na Política de Qualidade [v0.8.42] | Ciano em faixas largas reprovado (1.5); faixas claras da página em branco e cinza (E77) | A faixa "Com a Rumo" (S03b) e a do tempo de mercado (S09) ficam chapadas no novo token `azul-600` (`#0077CC`, cor definida pelo usuário), com texto, títulos, fio e botões em branco, como na página do site antigo. Branco sobre `azul-600` tem 4,66:1 (AA); o ciano `rumo-500` não serviria (2,6:1). Uma primeira versão em degradê `rumo-700` → `rumo-800` foi trocada pela cor do usuário. Depois, a pedido dele, a faixa do tempo de mercado passou ao `azul-700` (`#0066CC`) e a faixa da missão (S03) saiu do preto para o marinho `marinho-950` (`#0A1628`), tokens novos só desta página. Ordem da página: preto, azul, cinza, preto, azul, cinza. Em seguida, também a pedido dele, o fio dos títulos e a bolinha das top headlines passaram ao ciano `rumo-500` em todas as faixas, e o botão principal da faixa clara de clientes ficou ciano, exceção ao tom neutro (E73) só nesta página. Os cards dos princípios entram em cascata (`dur-slow`, intervalo de `dur-fast` / 2) e sobem no hover com o ícone em ciano | Pedido do usuário em 2026-12-14 (saída B, texto branco); publicada em 2026-12-14 |
| E79 | Logos coloridos e flutuando na Política de Qualidade [v0.8.42] | Logos de clientes monocromáticos (logo wall, M09, S29); nada de loop chamativo perto de texto de leitura (9) | Na faixa de clientes (S29) da Política de Qualidade, os 9 logos ficam nas cores originais, em cards brancos que flutuam o tempo todo (6px para cima e para baixo, ciclos de 4,8 s a 7,2 s em `ease-in-out`, cada coluna defasada). Com movimento reduzido, os cards ficam parados | Pedido do usuário em 2026-12-14 (saída B); publicada em 2026-12-14 |
| E80 | Título do hero maior na Política de Qualidade [v0.8.42] | Hero com foto inteira: título h2 de 48 px, igual aos títulos das seções (E68, E70) | O usuário quis o título do hero maior que os das seções, como na Home, em Softwares e na Terceirização. Na Política de Qualidade, o `h1` do hero usa `text-hero-wide` (até 60 px, peso 500), e a coluna de texto passa de 560 para 640 px. Os outros heroes com foto seguem em 48 px | Pedido do usuário em 2026-12-14 (saída B, só nesta página); publicada em 2026-12-14 |
| E81 | Página do Genial [v0.8.43] | Menu e rodapé levavam à Home | A página do Genial segue o modelo 12.4 com o conteúdo, as imagens e a ordem da página do Genial no portfólio de cases. A alegação de pioneirismo do portfólio fica de fora (base, seção 16). Menu e rodapé de todas as páginas apontam para a página. Detalhes e resultados confirmados pelo usuário e registrados na base (6.3 e 12.5) em 2026-12-14 | Pedida pelo usuário em 2026-12-14; publicada em 2026-12-14 |
| E82 | Página Sobre a Rumo [v0.8.44] | "Sobre" no menu e no rodapé levava à seção Quem somos da Home | História, reconhecimentos, valores, cultura e Rumo em Movimento numa página só, para dois públicos: empresas (soluções e diagnóstico gratuito) e talentos (#TimeRumo). Fatos só da base (1, 2, 3, 4, 7, 11, 13 e 16.3). Pendentes de confirmação: menção às 150 melhores do Brasil (base 16.3), fotos e detalhes do Rumo em Movimento, destino do botão de talentos e o prêmio de 2011 | Pedida pelo usuário em 2026-12-14; esboço aprovado em 2026-12-14 |
| E83 | Faixas claras e azuis na página Sobre [v0.8.45] | Faixas claras só nas páginas de produto e na Política de Qualidade (E73, E77); azul-600 em faixa só na Qualidade (E78); a Sobre no preto (E82) | A página Sobre alterna o preto com faixas brancas (`ink-0`) e cinzas (`ink-50`) do tom neutro e faixas chapadas em `azul-600`, como na Política de Qualidade, e a capa é editorial: título em `text-h2` (o tamanho das capas com foto do site) e só um parágrafo curto ao lado, no cabeçalho padrão `.sh` (título nas colunas 1 a 8, parágrafo em `text-body` nas colunas 9 a 12, até a margem direita do grid); embaixo, a foto larga da premiação do GPTW em Minas Gerais (`radius-panel`) com rótulo em vidro escuro e etiquetas em vidro branco; no canto inferior direito, sobreposto, um card copiado da referência e medido na escala da foto: branco, 350 × 306 px, `radius-panel`, respiro de 52 px em cima e 44 px nas laterais e embaixo, ícone preto de 26 px no centro, texto regular em `text-lead` com 235 px de largura e três linhas, e dois botões de 122 × 46 px (cinza `ink-400` e preto `ink-1000`); fica a 74 px da borda direita, começa a 61% da altura da foto e passa 81 px da borda de baixo; abaixo, abas que levam às seções da página e a faixa de logos dos clientes. Nas faixas claras, o trecho destacado dos títulos fica em `rumo-700` (ciano oficial para fundo claro), e não no preto das páginas de produto. O verificador aceita superfície clara em `sobre/index.html` | Usuário em 2026-12-14: a página precisava de mais vida, com azul, cinza e branco entre as seções (saída B) |
| E84 | Página Sobre na composição da referência Sterling [v0.8.46] | Sobre alternava o preto com faixas brancas, cinzas e azuis e tinha capa editorial com foto larga (E83) | A página é refeita inteira: fundo branco com o gelo do tema claro (`ice-*`, sem `data-tom="neutro"`), painéis pretos (`ink-1000`) arredondados em `radius-panel` e recuados 10 px das bordas da tela, e cards internos em `ink-900`. Medidas tiradas da referência a 1440 px: capa de até 770 px de altura com o conteúdo a 64 px da base, título em `text-display` e card de vidro de 480 × 240 px (10 px de respiro, foto quadrada de 220 px, `blur(20px)`); números em cards de 298 px de altura com respiro de 50 × 40 px; cards de serviço de 546 px que se empilham (sticky) e encolhem 6% quando o próximo sobe; marcos da história em cards de 310 px sobre um fio com pontos; botões da referência como pílulas escuras ou brancas com a seta num círculo. Ciano oficial para fundo claro (`rumo-700`) nos destaques das faixas claras | Usuário em 2026-12-14: "Refaça a pagina toda baseado na referencia: https://sterling.framer.media/" (saída B) |
| E85 | Página Sobre com as cores e a diagramação de texto da referência Sterling [v0.8.47] | Sobre tinha capa com brilho azul só na base e painéis e cards pretos (`ink-1000`, `ink-900`) (E84) | Capa: degradê de `azul-700` a `rumo-400` no alto, caindo ao `marinho-950` na base, com movimento lento (o `marinho-950` sai da exclusividade da Política de Qualidade só nesta capa). Painéis de serviços, setores, diferença e CTA e os cards de serviço e de cultura passam ao `azul-600`, com texto branco, botões secundários em contorno branco e destaques dos títulos em branco; os cards da diferença ficam em vidro sobre o azul. A linha do tempo passa do gelo ao branco. Textos medidos linha a linha na referência a 1440 px e igualados em número de linhas (largura máxima, tamanho do token e texto mais curto quando preciso): capa 3 e 3, manifesto 2, parágrafo de quem somos 3, títulos de seção 2, botões em 1 linha | Usuário em 2026-12-14: "copie o mesmo background da referencia", "quando o paragrafo tiver 2 linhas, o nosso tamem precisa ter duas linhas.. e isso vale para todos os textos do site e texto de botoes tambem" e "As seções da referencia que tiverem em azul aplicaremos o mesmo azul da seção 2 da pagina politica de qualidade" (saída B) |
| E86 | Página Sobre idêntica à referência Sterling [v0.8.48] | Capa num degradê CSS animado, títulos e parágrafos com o mesmo número de linhas da referência, mas não de caracteres, destaque dos títulos em `rumo-700` no claro, cards de serviço de 546 px com fotos de outras páginas, linha do tempo horizontal de nove marcos e setores numa lista que se acendia com a rolagem (E84, E85) | **Capa:** canvas WebGL2 com a turbulência em quatro camadas da referência, reescrita para a Rumo: as cores saem dos novos tokens `capa-950`, `capa-700`, `capa-600` e `capa-300` (as quatro da referência, só nessa capa), percorridas em OKLab, e um campo de baixa resolução guarda o empurrão do cursor; título no novo token `capa` (90 px, três linhas de 8, 13 e 14 caracteres, "Formamos especialistas em tecnologia."; o lema vai para o parágrafo), um botão azul e o card de vidro de 485 px. **Texto:** quebras medidas na referência a 1440 px (`br.q`, só no desktop) para o mesmo número de caracteres por linha nos títulos e parágrafos de quem somos, serviços, produtos, reconhecimentos e história. **Azul:** trecho destacado dos títulos no claro passa ao azul da marca `rumo-500`, a pedido do usuário (contraste baixo no branco, aceito por ele); botões "Ver cases", Política de Qualidade e da capa em `rumo-500`. **Medidas:** cards de números de 323 × 298 (`radius-2xl`), logos com 34 px de altura, cards de serviço de 520 px com foto de 560 px e botão branco da largura da coluna (`radius-xl`), título dos cards em `h3-xl` (44 px), títulos de quem somos, serviços e setores em `h2-xl` (55 px), fio cinza antes de "Ver cases", botão dos reconhecimentos alinhado à base da foto. **História:** quatro cards (1997, 2002–2009, 2017–2020, 2024–2026) com título em `h3-lg` (32 px) e fio de progresso suavizado pela rolagem, com um ponto que aparece em cada etapa. **Setores:** painel azul com foto na altura do painel e legenda na base; rótulo em pílula, como na referência, exceção ao padrão de top headline (E72) só nesta seção; os sete setores em `h2-xl` e o setor sob o cursor acende, anda 8 px e troca foto e legenda. **Fotos:** onze fotos do Magnific (quatro serviços, sete setores), claras com azul-marinho, sem texto nem marcas. Frases da faixa e títulos dos cards de produto no novo `h4-lg` (24 px) | Usuário em 2026-12-15: "eu queria A EXATA capa da referencia, animada igual", "o título e o subtitulo nao possuem o mesmo numero de caracteres da referencia", "A cor azul utilizada no titulo deve ser a cor da marca" e "a seção onde atuamos deve estar identica a referencia" (saída B) |
| E87 | Botões e capa da página Sobre no padrão do site [v0.8.49] | Botões próprios da página, copiados da referência (retângulo de 16 px com a seta num quadrado branco, em `rumo-500`; pílulas escuras com a seta num círculo; botão branco da largura da coluna nos cards de serviço) e título da capa em `capa` (90 px, três linhas), com parágrafo de três linhas longas e fio (E84 a E86) | Todos os botões da página passam a ser os do site: `btn btn-primary lg` (com a seta `ico`) e `btn btn-secondary lg`, no claro, no azul e na capa; nos cards de serviço, "Conhecer o serviço" vira o secundário em contorno branco. A capa volta ao bloco de título das outras páginas: título em `hero-wide` (60 px, duas linhas), parágrafo `lead` curto até 520 px, sem o fio, e o par de botões do site ("Conheça nossa história" e "Trabalhe conosco"). O degradê vivo em WebGL e o card do GPTW ficam. O token `capa` sai de `tokens.css` por não ter mais uso | Usuário em 2026-12-15: "os botões desta pagina devem estar no padrão do nosso site e eles nao estão" e "o bloco de título da hero Esta exagaradamente grande, isto é, o titulo, subtitulo. trabalhe melhor esta diagramação" |
| E88 | Página Sobre refeita na estrutura do usuário [v0.8.50] | Página branca com painéis azuis na composição da referência Sterling (E84 a E87): números, serviços em cards empilhados, setores, duas visões, perguntas e CTA próprio | Só a capa em WebGL fica, na construção da referência e nos tamanhos das capas de PriceFleet e Infraestrutura: rótulo, título em `h2` (48 px, `text-wrap: balance`), subtítulo em `lead` (20 px), fio e um botão `btn-primary btn-luz lg`; à direita, card de vidro desfocado (tinta do `ink-0` ao `ink-1000`, `backdrop-filter` com desfoque e menos saturação, contorno com brilho no topo) com a foto do time, alinhado à base do botão. Depois dela, no preto do site com faixas claras neutras (E73): segmentos em loop na faixa da Home (S24, oito segmentos com ícone `dm-*`); história com o ano grande preso à esquerda que troca com os marcos (S15); Brasil em pontos com Minas Gerais em azul, Lagoa Santa pulsando e linhas para capitais de todas as regiões (S03b); cultura do RH e da liderança presentes em bento, com o card azul dos mais de 20 benefícios (S10); ações internas em mosaico de fotos (S09); Rumo em Movimento com origem, três números, como funciona em seis passos e galeria que corre na horizontal com a rolagem (S05); GPTW com foto e os rankings do Brasil e de Minas (S28); ISO 9001 e o que a norma significa (S28); quatro produtos e o botão "Ver cases" (S30); card final do padrão (S14, E72). Fotos das ações internas e do Rumo em Movimento ficam demarcadas até o usuário enviar. Saem os tokens `h2-xl`, `h3-xl`, `h3-lg` e `h4-lg`, sem uso | Usuário em 2026-12-15: "Esta pagina está reprovada. a única coisa que me agradou ate entao foi a capa da hero", com a ordem dos blocos e o pedido de uma página que valorize a cultura, mostre a força no mercado e evidencie as ações internas. Na revisão da capa: "A tipografia da seção hero está exageradamente grande e a construção está diferente da referência", "Quero o padrão de tamanho de títulos do meu site e subtítulo e o botão CTA também" e "O card paralelo precisa ter um efeito de desfoque, efeito vidro de fundo" |
| E89 | Página Sobre no visual claro da Codify [v0.8.51] | O conteúdo da E88 fica; muda só o visual, na referência codify.framer.website: fundo branco e faixas `bg-sunken`, títulos centralizados, cards pastel (cor da paleta misturada ao fundo, contorno no mesmo tom, `radius-xl`). Segmentos em faixa cinza de largura total; história em cards pastel que se empilham na rolagem; mapa num painel cinza com abas que acendem a sede, o Brasil ou Minas; cultura em cinco cards com mini-interfaces de cada pilar; ações internas na única faixa escura, com duas fileiras de fotos em sentidos opostos; Rumo em Movimento com foto em forma orgânica, aspas, números, passos com ícone e galeria horizontal; GPTW em três cards com o do meio escuro; ISO 9001 em caixas que abrem; produtos em cards com foto; CTA final claro com rostos e formas em ciano flutuando, exceção ao card final da E72 só nesta página. Rótulos seguem o padrão do site (bolinha azul e caixa alta), não as pílulas da referência. | O usuário aprovou o conteúdo e reprovou o design ("o conteúdo está aprovado. mas o design nao"), apontou o preto pesado como o que mais incomodava, mandou a referência Codify e aprovou o esboço que mapeava cada bloco numa seção dela. |
| E90 | Sobre: sem mapa, ações internas em azul e selos [v0.8.52] | Sai a seção Onde estamos (S03b), com o mapa, as abas e o script dela. As ações internas trocam o preto pelo painel azul da capa (`azul-600`, cantos `radius-panel`, 10 px das bordas), com títulos e texto em `ink-0` e espaços de foto em listras brancas. Os cards Brasil e Minas Gerais do GPTW ganham o selo de cada um (o nacional é o mesmo da Home; o de Minas veio do usuário) e a ISO 9001 ganha o selo NBR ISO 9001:2015 da Home acima do rótulo. Arquivos em `assets/sobre/selo-*`. | Pedido do usuário: "é para manter a seção ações internas e remover a seção Onde estamos"; as ações internas em "aquele azul [...] não é o azul da marca é o outro azul"; no GPTW "faltou os selos" e na ISO 9001 "faltou o selo". |
| E91 | Sobre: capa centralizada [v0.8.53] | A capa mantém o painel azul com o degradê em WebGL e passa a ter o texto centralizado, só com rótulo, título, subtítulo e botões. Título em `h2` (48 px) em duas linhas fixas, a primeira maior ("Desde 1997, formando as pessoas" / "que movem a tecnologia."), soltas no celular. Subtítulo em `lead` com 28em de largura, mais estreito que o título. Botões `btn-primary btn-luz lg` ("Conheça nossa história") e `btn-secondary lg` ("Ver nossa cultura"). Saem o fio e o card de vidro com a foto do time. | Pedido do usuário: "Deixe a seção hero com o texto centralizado. Teremos topheadline, headline, subheadline e botões apenas"; título "em duas linhas, sendo a primeira linha maior que a segunda"; subtítulo "menor que o parágrafo do título em largura". |
| E92 | Sobre: história em cards neutros e iguais [v0.8.54] | Os nove marcos da Nossa história deixam os tons pastel e ficam iguais: fundo `bg-sunken`, contorno `border`, ícone em `azul-600`, ano em mono. Todos têm a mesma altura e o texto em duas linhas (no desktop, duas linhas fixas; no celular, quatro linhas de altura mínima para igualar). Os textos foram reescritos para caber em duas linhas e deixam de citar soluções pelo nome: Genial vira "nosso primeiro produto próprio", Telemedicina Veterinária vira "um aplicativo de telemedicina veterinária" (título "Telemedicina no mundo") e PriceFleet vira "um novo produto SaaS da Rumo". | Pedido do usuário: "os cards de várias cores deixaram uma impressão estranha. quero algo menos colorido"; "não quero citar nossas soluções como a telemedicina veterinária e o PriceFleet"; "todos os cards devem possuir o mesmo tamanho e o padrão de duas linhas em texto". |
| E93 | Sobre: avatares ilustrados, Ações internas lado a lado e Rumo em Movimento como case [v0.8.55] | Nos cards Plano de carreira, Feedback constante e RH sempre presente, as fotos recortadas do time dão lugar a três avatares ilustrados em SVG (`assets/sobre/avatar-1..3.svg`: fundo claro da paleta, camisa em `azul-600` ou `ice-700`, três tons de pele e três cabelos). O CTA final mantém as fotos. Nas Ações internas, o cabeçalho fica no grid de 12 colunas: rótulo e título nas colunas 1 a 6, texto nas colunas 8 a 12, alinhados pela base; no celular, um abaixo do outro. No Rumo em Movimento, o rótulo vira "Saúde e bem-estar · desde 2023", o título vira "Rumo em Movimento, o nosso maior case interno." e a assinatura "Programando um novo estilo de vida." desce para uma linha em `h4` depois das aspas em `azul-600`. | Pedido do usuário: na Cultura, "substitua as fotos das pessoas nos círculos por avatares ilustração svg"; nas Ações internas, "deixe apenas o título na esquerda e um texto paralelo à direita no padrão do site"; no Rumo em Movimento, o título "não deixa claro ao espectador sobre o que estamos falando", e ele quer trabalhar "numa pegada mais nosso maior case interno", com fluidez de leitura a partir da seção anterior. |
| E94 | Sobre: fotos reais nas Ações internas [v0.8.56] | As duas fileiras do painel azul passam a mostrar dez fotos do time, tiradas da página FOTOS RUMO do arquivo Figma Social Media: chá de fraldas, festa junina, encontros, comemoração do GPTW e entregas de cestas. Cada foto é recortada em 4:3, exportada em WebP de 960 × 720 (`assets/sobre/acoes-01..10.webp`) e ocupa o quadro arredondado inteiro, com `object-fit: cover`. A primeira fileira e a segunda alternam os temas para não repetir cestas lado a lado. A cópia da fileira que fecha o laço do letreiro leva `alt` vazio. O quadro anula o filtro de logotipo que a base aplica a `.set img`. O recorte do chá de fraldas tira o nome do bebê escrito na mesa. | Pedido do usuário: "Adicione as fotos do link na seção Ações internas". |
| E95 | Sobre: fotos reais no Rumo em Movimento [v0.8.57] | A forma orgânica ao lado do título recebe a foto das equipes reunidas na quadra de areia, recortada em quadrado (`assets/sobre/rm-equipes.webp`). A galeria que corre com a rolagem recebe oito fotos (`assets/sobre/rm-01..08.webp`), tiradas do arquivo Figma "Rumo em Movimento · Comunicação" (páginas 2025, Fotos · Trilha e Fotos · Aula de Artes Marciais): rapel, turma de artes marciais, boxe, escalada, treino na quadra de areia, corrida, luvas e o grupo à beira da lagoa. As fotos alternam os temas. Os quadros estreitos usam o recorte 380 × 520, e os largos (a cada três) 560 × 520, exportados em dobro para telas densas e preenchidos com `object-fit: cover`. As artes prontas de redes sociais (com texto e selos) ficaram de fora; só entraram fotos limpas. | Pedido do usuário: fotos do Rumo em Movimento nos links "ARTES MARCIAIS", "TRILHA" e "2025". |
| E96 | Sobre: produtos na blocagem da Home [v0.8.58] | Quatro cards pequenos lado a lado, foto 4:3 em cima e setor, nome e uma linha embaixo, o card inteiro como link (referência Codify, E89); botão "Ver cases" em `btn-primary lg` | A seção usa a blocagem da Home (`.pd-grid`): grade de duas colunas no `gutter`, cards com 36 px de respiro, `radius-panel` e 40 px entre foto e texto, foto com 320 px de altura e `radius-lg`. PriceFleet e SGAE ficam lado a lado; DataCar e Genial ocupam a largura inteira com texto e foto lado a lado, e o Genial vem espelhado (foto à esquerda) para as duas faixas não se repetirem. Cada card tem setor, nome em `h3`, a linha de descrição e o botão secundário "Conhecer o [produto]", como na Home. As cores da página ficam: fundo `bg-sunken`, setor em mono `fg-subtle`, texto `fg-muted`. No claro, o contorno do botão secundário usa `border-strong`, porque o da base é branco e some no cinza. O botão final vira "Confira nossos cases" em `btn-primary btn-luz lg`, o mesmo da capa. No tablet e no celular, tudo numa coluna, com a foto sempre em cima. | Pedido do usuário: "a seção Produtos próprios precisa ser blocada conforme a seção de produtos próprios da home. apenas o estilo de blocagem, as cores mantém do jeito que está"; o botão "pode ser Confira nossos cases e precisa estar no padrão oficial do site". |
| E97 | Sobre: produtos em 2 × 2 com o texto dos cards da Home [v0.8.59] | Dois cards em cima e dois largos embaixo (E96), com setor, nome e uma linha; cabeçalho em `.cab-e`, onde o texto caía numa segunda linha da grade, abaixo e à direita do título | Os quatro produtos ficam em 2 × 2, todos no mesmo card (foto em cima, texto embaixo). O texto segue a estrutura da Home: top headline "Produto · Setor" em mono, título em `h3` de duas linhas (com altura mínima de duas linhas), subtítulo de duas linhas no computador (com altura mínima de duas linhas) e o botão secundário "Conhecer o [produto]" preso ao pé do card, para os botões de uma fileira ficarem na mesma altura mesmo quando um subtítulo quebra em três linhas no tablet. Títulos e subtítulos de PriceFleet, SGAE e DataCar vêm da Home; os do Genial, da página do produto e da base (6.3). O cabeçalho passa ao grid de 12 colunas das Ações internas: rótulo e título nas colunas 1 a 6, texto nas 8 a 12, alinhados pela base; no celular, um abaixo do outro. | Pedido do usuário: "são 4 cards. então precisamos fazer 2 cards na fileira de cima e 2 na de baixo"; "a informação dentro do card deve ter a mesma estrutura da seção da home: top headline, título padronizado em duas linhas, subheadline padronizada em x linhas e botão"; "o título da seção e o texto paralelo estão desalinhados". |
| E98 | Sobre: card final no padrão do site [v0.8.60] | Exceção da E89: faixa clara própria com título centralizado, rostos do time e formas em ciano flutuando ao redor | A última seção usa o card final do padrão (E72): o card escuro da página de IA, com a ampulheta de pixels por trás e a grade de pontos que segue o cursor, rótulo, título, texto, botão primário e link. Para manter a página limpa, a faixa fica no fundo claro (`bg`) em vez do preto, o card leva `data-surface="dark"` e a sombra passa a `shadow-md`; os pixels da ampulheta aparecem leves no branco em volta do card. O texto e as ações da página ficam: "#TimeRumo", "Quer fazer parte dessa história?", "Trabalhe conosco" e "Fale com o comercial". Saem os rostos, as formas flutuantes e a animação própria. | Pedido do usuário: "precisamos deixá-la com o padrão do site, isto é, adicionar o container retangular com os pixels em movimento; se possível, tente manter a estética clean". |
| E99 | Sobre: nova foto na capa do Rumo em Movimento [v0.8.61] | Foto das equipes na quadra de areia (E95) | A forma orgânica ao lado do título recebe a foto do grupo de uniforme no dia de trilha, enviada pelo usuário (1747 × 867), recortada em quadrado no centro (`assets/sobre/rm-equipes.webp`, 867 × 867). O recorte deixa de fora as pontas da foto, onde estão os dois guias da empresa de aventura. | Pedido do usuário: "troque a foto da capa da seção Rumo em Movimento". |
| E100 | Sobre: fatos do Rumo em Movimento, GPTW em azul e CTA claro de volta [v0.8.62] | Rumo em Movimento com "quem quiser forma equipe", "50% da inscrição pagos pela Rumo" e encontros descritos como trilha e luta; card do meio do GPTW em `ink-950` com o número em ciano; foto do GPTW em 21:9 centralizada, sem o troféu; última seção no card padrão (E98) | Rumo em Movimento: o texto diz que a inscrição é voluntária e cita o kit (uniforme, garrafinha e outros itens); o terceiro número vira "+70% do custo pago pela Rumo, sem fins lucrativos"; o passo Encontros fala de experiências imersivas na natureza, no esporte e em treinos funcionais; o passo Pontuação vira Premiação, com R$ 1.500, R$ 500 e R$ 250 para os três primeiros. Fatos registrados na base (4.4). GPTW: o card do meio passa a `azul-600`, o mesmo azul das Ações internas, com número e texto em `ink-0`; a foto larga passa a 16:9 ancorada embaixo (`object-position: 50% 90%`) para mostrar o troféu. Última seção: volta a faixa azul-clara da E89, com título centralizado, rostos e formas flutuantes, a pedido do usuário; desfaz a E98. Os botões passam ao padrão da capa: "Trabalhe conosco" em `btn-primary btn-luz lg` e "Fale com o comercial" em `btn-secondary lg` com seta e contorno `border-strong`, visível no claro. | Pedido do usuário: participação "voluntária"; "o primeiro colocado ganha 1500 reais, o segundo 500 e o terceiro 250"; "projeto sem fins lucrativos custeado mais de 70% pela Rumo"; "o kit que eles recebem, uniforme, garrafinha"; encontros como "experiências imersivas na natureza, esporte, funcional"; "troque o card preto por azul"; "ajuste a foto para aparecer o troféu"; na última seção, "gostei da forma que estava antes… volte ao que estava e padronize os botões". |
| E101 | Sobre: avatares na última seção [v0.8.63] | Fotos recortadas do time nos três círculos flutuantes (`assets/sobre/av-1..3.webp`) | Os círculos usam os mesmos avatares ilustrados em SVG da Cultura (`assets/sobre/avatar-1..3.svg`, E93), com a moldura branca e a sombra de antes. A página não usa mais fotos recortadas do time como avatar. | Pedido do usuário: "as fotos em círculo da última seção precisam entrar no padrão avatar". |
| E113 | Guia alinhado ao site publicado [v0.8.75] | O guia ainda descrevia regras que o site no ar não segue: container de 1720px e margem de até 64px, nenhuma seção clara no site, grão de 3,5% a 5% (2,5% no claro em `soft-light`), card com raio de no máximo 12px, foto integrada ao fundo com fade, `#3D3D3D` sem texto, títulos em 600 no checklist, botão em um tamanho só e sem a variante com luz, sem uma referência única de como o site é hoje | Seção 0.1 com o retrato das 19 páginas no ar (botões, tipografia, cores, textura, fotografia e diagramação), medido em 1440px em 2026-12-22. `tokens.css`: `container-max` de 1720px para 1440px, `page-margin` de `clamp(1.5rem, 5.5vw, 5rem)` para `clamp(1rem, 5.5vw, 5rem)`, `grain-opacity` 6% e `grain-blend` `overlay` também no claro. Guia: superfícies por tipo de página (2.3, 8.10), contrastes do preto puro e do claro neutro (2.4), peso 600 só em detalhes de interface (3.2), título do hero por tipo de página e FAQ em `body` 400 (3.3, S13), top headline (3.5, 10.3), grid de 1440px (4.2), repertório de diagramações (4.6), raios por uso (5.1), banco de imagens na hierarquia, três formas de pôr a foto, logos de clientes e proporções (7.1, 7.2, 7.7), grão (8.1), botões `lg`/`sm`, primário com luz, ação em lista e onde cada um aparece (10.1), checklist (20). O que destoa do padrão virou pendência (P14 a P17), sem mudar o site | Pedido do usuário: "revisasse o site que foi publicado e atualizasse o design system no que tange a padrão de botões, tipografia, cores, textura, fotografias, diagramação". A versão oficial é a publicada (decisão de 2026-11-16) |
| E112 | Otimização para buscadores, IA e celular [v0.8.74] | Um diagnóstico do site no ar (nota 6,6) apontou: textos de 11px, títulos e descrições fora do tamanho, falta de link canônico, de dados estruturados, de `llms.txt` e de `sitemap.xml`, imagens sem `srcset` e sem texto alternativo, PNG e JPG em vez de WebP, fontes e scripts que travam o carregamento e links só com ícone | `--text-mono-micro` de `0.6875rem` para `0.75rem` e os `font-size:11px` das páginas trocados por `var(--text-label)`: nenhum texto abaixo de 12px. Novo `scripts/otimizar-paginas.py`, que roda depois de qualquer geração de página e faz o resto: título (50 a 60) e descrição (120 a 160) pela tabela META, canônico, Open Graph, JSON-LD (Organization, WebSite, página, BreadcrumbList e Service) com os fatos já publicados no rodapé, fontes do Google com `preload`, bibliotecas com `defer` e os scripts da página depois delas como `type="module"`, WebP no lugar de PNG/JPG quando menor, versões de 480, 800 e 1200px com `srcset`, texto alternativo em todas as imagens, `.sr-only` nos links só com ícone, `llms.txt`, `llms-full.txt` e `robots.txt`. No Azure: `sitemap.xml` na raiz, compressão e cache no nginx | Pedido do usuário, com o relatório do diagnóstico: "CORRIJA TODOS OS PROBLEMAS" |
| E111 | Revisão antes da troca do site [v0.8.73] | "Carreiras" levava à Home; as notícias da Home apontavam para `noticias/`, que não existe mais; o compartilhar no LinkedIn usava o endereço do GitHub Pages; a 404 era a do site anterior; o formulário da Terceirização abria o e-mail do visitante | "Carreiras" (menu, menu do celular e rodapé) e "Ver vagas abertas" do Contato levam a `https://jobs.compleo.app/rumosolucoes/joblist`, em nova aba. As notícias da Home são os dois artigos do blog, cada cartão no seu artigo, em duas colunas, com o título "Do blog da Rumo". Compartilhar usa `https://rumosolucoes.com/blog/<artigo>/`. Nova `404.html` na raiz, com menu, rodapé e títulos do padrão (E72) e links pela raiz do site (`<base>`), para qualquer endereço que não existe. O formulário da Terceirização envia para a API do site. A marca do app de telemedicina veterinária saiu também dos arquivos internos do repositório e do Figma. As bibliotecas externas (Lenis, GSAP) carregam com `integrity` (SRI) e `crossorigin`: ao trocar a versão, recalcule o hash. Os formulários mostram um aviso próprio quando a API limita os envios (429). Saiu do artigo de outsourcing a reportagem de apoio que não existe mais | Revisão de segurança e links pedida pelo usuário; respostas do usuário: "Carreiras deve ir para https://jobs.compleo.app/rumosolucoes/joblist", "noticias da home deve ir para a pagina blog e cada artigo pro seu respectivo artigo", "eles precisam compartilhar o link do proprio artigo", formulário "precisa chegar e seguir o back end do antigo site", "nao é para citar [a marca] em lugar nenhum" |
| E110 | Contato no menu [v0.8.72] | Links do menu: Serviços, Produtos, Sobre, Carreiras e Blog; a página de contato só era alcançada pelo botão "Diagnóstico gratuito" e pelo rodapé | "Contato" como último link do menu, depois de Blog, no computador (14px, como os demais) e no menu do celular, em todas as páginas, levando a `/contato/`. As fontes que guardam o menu (a Home em `.claude/fontes-paginas/home-v2/fonte-home-anterior.html`) também ganham o link; as demais páginas copiam o menu das páginas publicadas. | Pedido do usuário: "temos que adicionar a opção Contato no menu superior de todas as páginas"; ele escolheu mudar a rota (saída B) |
| E109 | Página de Contato no preto, com versão clara [v0.8.71] | Sem página de contato no site do GitHub (o botão "Diagnóstico gratuito" levava a `/contato/`, que não existia); a v1 da página, em painel escuro com card branco, foi recusada pelo usuário | Página `/contato/` que abre no preto do site (painéis no degradê `ink-925` → `ink-950` sem contorno, campos em `surface`, títulos em degradê com o trecho em azul). Ao lado do rótulo "Contato" fica o botão discreto "Ver versão clara" (ícone de sol, `text-caption`, contorno `border`), que troca para a versão clara: `data-claro` e `data-tom="neutro"` no `html`, `data-surface="light"` no `main`, menu em vidro branco com logo e links escuros e títulos 100% pretos; o botão passa a "Ver versão escura". A escolha fica no navegador (`localStorage`) e é aplicada antes de pintar a página. O botão fica na página, e não no menu, para não mudar a navegação (10.5). Na versão clara, o rodapé continua no preto. Título `display` à esquerda e texto à direita alinhados pela base, com o texto em até 3 linhas a partir de 1280px; linha cinza de 1px em `border`, na largura do grid, entre todas as seções; formulário em painel `bg-sunken` de `radius-2xl` com a foto vertical do profissional da Rumo ao lado e a etiqueta "Time Rumo"; quatro canais em colunas centralizadas com ícone em círculo branco e `shadow-md` (WhatsApp, e-mail, endereço e redes sociais); painel final `bg-sunken` de Trabalhe conosco (plano de carreira, feedback constante, treinamentos internos, mais de 20 benefícios, RH presente e GPTW, da seção 4.5 da base), com os botões "Ver vagas abertas" (vagas da Rumo no LinkedIn) e "Conhecer a nossa cultura" (página Sobre) e duas fotos verticais em 3:4 (festa do GPTW e Rumo em Movimento). Todas as fotos da página são verticais e enquadradas no rosto. O formulário envia para a API do site (`POST /api/contact-submissions`) com os campos dela (10.4). Sem horário de atendimento, que não está na base. Gerador em `.claude/fontes-paginas/contato/gerar.mjs`. O verificador aceita seção clara em `contato/` | Pedido do usuário: "criar a pagina de contato" com formulário, contato e redes sociais, "manter a infraestrutura do backend do site main", "desenvolver apenas o front" e "utilizar a referência da imagem adaptada à nossa identidade visual"; depois de recusar a v1 ("100% reprovado"), enviou uma nova referência de página de contato clara. Depois pediu uma versão no preto "para testar" e decidiu manter as duas: a página "inicia-se preta" e tem a opção de mostrar a versão clara; escolheu o botão na página (saída A) em vez de um seletor no menu. Na revisão da v2: "o parágrafo na direita precisa ter apenas 3 linhas", "uma linha cinza divisória que separa cada seção", "a última seção precisa ser voltada para trabalhe conosco" e fotos "priorizando fotos verticais e que tenham um bom enquadramento" |
| E108 | Balão do WhatsApp comercial [v0.8.70] | Sem contato direto fixo na tela | Balão redondo no azul da marca, fixo no canto inferior direito de todas as páginas, abrindo conversa no WhatsApp comercial com mensagem pronta; aviso ao lado dele, na mesma altura, que pode ser fechado | Pedido do usuário: "balão flutuante nas páginas com o ícone do whastapp suspenso", número e mensagem confirmados por ele; "precisava de um balaozinho indicando que é so clicar" e "deve ser paralelo ao botão, sendo o botão maior um pouco" |
| E107 | Redes sociais no rodapé [v0.8.69] | Rodapé sem redes sociais "por enquanto" | Quatro círculos com ícone em traço abaixo dos selos ISO e GPTW (TikTok, Instagram, Facebook, LinkedIn), em todas as páginas; hover no azul da marca | Pedido do usuário: "Precisamos colocar todas as redes sociais da rumo tambem" no rodapé |
| E106 | Página do blog na estrutura da referência do usuário [v0.8.68] | Lista no preto com o artigo mais recente em destaque e grade dos demais, card final da E72, azul `rumo-700` nas faixas claras | Estrutura de frameworkdigital.com.br/blog (12.6): capa em painel com o degradê vivo da Sobre, título na margem esquerda e frase na margem direita do grid, lista em uma coluna com barra lateral fixa, paginação sempre visível, sem card final, todo azul em `rumo-500` | Pedido do usuário: "EU GOSTEI DE ABSOLUTAMENTE TUDO DESTA PAGINA", "Retire o card de ultima seção", "precisa ter isso no fim da pagina" (paginação), "EU QUERO QUE VOCE DEIXE O AZUL DA MARCA" e a capa "mesma capa animada da pagina sobre a empresa" |
| E105 | Blog em código: lista e artigo [v0.8.67] | 12.6 previa artigo com corpo no escuro em coluna de 720px e índice lateral sticky; o link "Blog" do menu e do rodapé e o "Ver todas as notícias" da Home levavam à âncora `#conteudo` da Home ou a `noticias/`, que não existe | Página `/blog/` com destaque e grade; página de artigo com corpo claro no tom neutro, texto e cabeçalho na largura do grid, índice recolhível no topo, mídia no texto, tabela, compartilhar (LinkedIn, Stories, link), avaliação e comentários moderados no Supabase; links do menu, do rodapé e da Home para `/blog/`. O verificador aceita seção clara em `blog/` | Pedido do usuário: "o paragrafo da headline e subheadline deve ir da margem do grid lateral ate a outra margem", "aquele menu lateral 'Neste artigo'... restringe a largura do paragrafo", e pediu Stories, comentários, estrelas, fotos e vídeos no texto e data de publicação; corpo claro aprovado no plano do blog |
| E104 | Case de telemedicina veterinária sem a marca do cliente [v0.8.66] | Página do case com a marca do app do cliente no nome, no endereço, no rótulo, nos textos, nas descrições das imagens, nos nomes dos arquivos, no menu e no rodapé, e com o logo visível nas telas do app e o símbolo da marca pintado na parede da capa | O case se chama Telemedicina Veterinária, em `/produtos/telemedicina-veterinaria/`, com o rótulo "Case Rumo · Telemedicina Veterinária" e o segmento "Saúde animal" no menu Produtos. A marca não aparece em nenhum lugar do site: textos e perguntas falam em "o app" e "o cliente"; imagens em `assets/produtos/telemedicina-veterinaria/` com o logo desfocado nas telas (login, topo do celular, selo redondo e ícone da tela de atendimentos) e o símbolo da parede da capa apagado com a cor da parede. Como o serviço foi descontinuado, o funcionamento do app fica no passado; o que a Rumo fez continua como case. | Orientação da chefia ao usuário, em 2026-12-15: não citar mais a marca, porque o serviço foi descontinuado, mas manter o trabalho como case da Rumo, tratado como Telemedicina Veterinária. |
| E103 | Segmento ao lado dos itens de Produtos [v0.8.65] | Lista de Produtos só com nomes (E37), na ordem PriceFleet, DataCar, SGAE, Genial, Telemedicina Veterinária, Agente de RH, Outsourcing de TI | Outsourcing de TI em primeiro; cada item com o segmento ao lado do nome (`span.dd-seg`, `text-caption`, `fg-subtle`, 24px de respiro, alinhado à direita), no menu do computador e embaixo do nome no menu do celular: Outsourcing de TI, bancos, seguradoras e indústrias; PriceFleet, locadoras de veículos; DataCar, mercado automotivo; SGAE, saneamento básico; Genial, controle de ponto; Telemedicina Veterinária, telemedicina veterinária; Agente de RH, recrutamento e seleção. Serviços segue só com os nomes. | Pedido do usuário: "deixar Outsourcing TI em primeiro" e "uma frase ao lado de cada título para falar o segmento daquele produto". Ele escolheu mudar a rota (saída B) e aprovou as frases tiradas da base. |
| E102 | Telemedicina Veterinária, Agente de RH e Outsourcing de TI no menu Produtos [v0.8.64] | O link "Cases" do menu e do rodapé e o botão "Confira nossos cases" da Sobre levavam à âncora `#conteudo` da Home; os três cases do portfólio que não têm página de produto (Telemedicina Veterinária, Agente RH, Outsourcing) não tinham página no site; o Telemedicina Veterinária só aparecia no rodapé, com link para a Home | Três páginas no modelo de produto (E73), na composição das páginas do portfólio de cases (navarrovaz.github.io/PortifolioRumo): `/produtos/telemedicina-veterinaria/`, `/produtos/agente-rh/` e `/produtos/outsourcing/`, no menu Produtos (desktop e celular) e no rodapé de todas as páginas. O modelo ganha `rotulo` para a micro label da hero: "Case Rumo · Telemedicina Veterinária" (app de cliente, redesenhado e evoluído pela Rumo), "Rumo AI · Agente de RH" e "Serviço Rumo · Outsourcing de TI". Telemedicina Veterinária e Outsourcing usam as imagens do portfólio (nomes de pessoas desfocados nas telas do app); o Agente de RH, que lá não tem imagens, ganha telas desenhadas em SVG com candidatos só por iniciais (`.claude/fontes-paginas/agente-rh/telas.mjs`), até haver prints reais. Números só da base ou confirmados: 500+ currículos por dia no Agente de RH; +70.000 demandas, erro abaixo de 2% e pico de 40+ no maior cliente no Outsourcing; 2 países e 24h no Telemedicina Veterinária. Ficam de fora os números e as ferramentas não confirmados (85% e 100% no Agente de RH; n8n, GPT-4, Claude, Evolution API; três etapas, gateway em Real e Dólar e teleinterconsultas no Telemedicina Veterinária). A página `/cases/` e o link "Cases" saem do menu, do rodapé e da Sobre. | Pedido do usuário: "remover a página case do menu e esta página e, ao invés de criar a página cases, criar uma página de produtos para outsourcing, agente de RH e Telemedicina Veterinária". Escolhas dele: Telemedicina Veterinária como app de cliente; só o 500+ confirmado entre os números; telas desenhadas para o Agente de RH. |

## 19. Pendências

| # | Pendência | Bloqueia |
|---|---|---|
| P1 | Cor do logo: SVGs oficiais em `#05AAE2`, manual em `#00ACE5` (seção 13) | Exportação final do logo para o site |
| P2 | Paletas e logos de Rumo AI, Sófi, Genial, SGAE e Telemedicina Veterinária | Acentos das páginas de produto |
| P3 | Sessão de fotos reais (lista na seção 7.2) para trocar o banco de imagens dos serviços, produtos e Home [v0.8.75: Sobre, Contato e Política de Qualidade já têm fotos reais do time] | Fotos reais em serviços e produtos, Carreiras |
| P4 | Lista de clientes autorizados para logo wall, cases e depoimentos | S08, S10, depoimentos |
| P5 | Referências de sites em Framer | Afinamento da direção (serão avaliadas contra este documento) |
| P6 | ~~Destino do arquivo no Figma~~ Resolvida: arquivo `Rumo · Site · Design System` no time Marketing Rumo | |
| P7 | Copy do site (manifesto, títulos, CTAs) | Templates com texto real |
| P8 | ~~Aprovação das evoluções E01 a E16~~ Resolvida: E01 a E25 aplicadas ao manual em 2026-10-23 | |
| P9 | ~~Avaliações reais do Google: link do perfil ou prints, com nota média e total [v0.5]~~ Resolvida em 2026-11-30: perfil lido, 28 avaliações, média 5,0; as de clientes entraram na S17 | Seção S17 |
| P10 | Lista final e logos oficiais da faixa de tecnologias (o usuário citou uma imagem que não chegou; a versão atual usa a stack da base institucional, com nome escrito onde não há logo livre: COBOL, SQL Server, IBM DB2, Azure) | Seção S10b |
| P11 | Divergências do site anteriores à v0.6, listadas em `design-system/pendencias.json`: decidir entre ajustar o site ou registrar a rota no design system | Conformidade total da Home |
| P12 | ~~Envio do formulário de proposta da Terceirização: hoje abre o e-mail do visitante com o pedido pronto; ligar um serviço de formulários ou CRM [v0.8.3]~~ Resolvida na v0.8.73 (E111): o formulário envia para a API do site | Medição de conversão da página |
| P13 | Espelhar a v0.8.3 no Figma (tokens neon, M19, M20 e a página de Terceirização): a conexão do Figma precisa ser autorizada | Paridade Figma e código |
| P14 | [v0.8.75] Rótulo dos cards de produto em `brand-text` (Home e Softwares, três em cada) enquanto o mesmo rótulo na Sobre e todas as top headlines estão em `fg-muted` (E72). **A:** passar para `fg-muted` com a bolinha. **B:** registrar o azul como rótulo de card de produto | Coerência das top headlines |
| P15 | [v0.8.75] Títulos de card em 20px com dois espaçamentos: -0,01em, o do token `h4` (Home, Softwares), e -0,04em (produtos, Política de Qualidade, Privacidade, artigo); Terceirização e Infraestrutura misturam os dois. **A:** todos no token. **B:** mudar o token `h4` para -0,04em | Escala tipográfica (3.3) |
| P16 | [v0.8.75] A Sobre usa peso 600 nos títulos de card (17 a 28px, nove `h3`, seis `h4`), fora da regra 3.2. **A:** voltar para 500. **B:** liberar 600 nos cards das páginas claras | Pesos (3.2) |
| P17 | [v0.8.75] Pergunta do FAQ: o guia pedia 16px peso 500 (S13) e o site usa 17px peso 400 em todas as páginas. O guia passou a descrever o site (saída B provisória, E113); confirmar ou pedir 16px/500 de volta | Perguntas frequentes (S13) |

---

## 20. Checklist de página

Antes de considerar uma página pronta:

**Direção**
- [ ] Cada dobra tem um protagonista só?
- [ ] Os três níveis de leitura estão claros (mensagem > conteúdo > camada técnica)?
- [ ] No máximo dois efeitos da camada técnica por viewport?
- [ ] Nenhum item da lista de reprovações (1.5)?

**Cor**
- [ ] Componentes usam só tokens semânticos?
- [ ] Ciano só aponta (CTA, ícones, rotas, brilho de card, a frase final do manifesto [v0.7])?
- [ ] Títulos em `heading-gradient` com um só trecho em `brand-text` (no claro, `fg` sólido)?
- [ ] Nenhum bloco de ciano chapado (exceto o fundo da S03 travada, E30), nenhum card branco sobre preto?
- [ ] Verde só em status real? Vermelho só em erro?
- [ ] Contrastes AA conferidos (2.4)? Faixas claras só nas páginas de produto e institucionais, no tom neutro [v0.8.75]?

**Tipografia**
- [ ] Só Inter (+ Geist Mono em labels e HUD)?
- [ ] Títulos em 500, tracking negativo, `text-wrap: balance`? Título do hero no tamanho do tipo de página (3.3) [v0.8.75]?
- [ ] Top headline com bolinha e mono em `fg-muted`, sem caixa em volta?
- [ ] Corpo de 16px ou mais, até 65 caracteres por linha?

**Layout**
- [ ] Alinhado ao grid de 12 colunas, dentro do `.wrap` de 1440px [v0.8.75]?
- [ ] Seções seguidas com diagramações diferentes (4.6)?
- [ ] Raios: 12px em cards e fotos, 24px em painéis, pílula em botões (5.1)?
- [ ] Botões no padrão: `lg` ou `sm`, primário com luz + secundário no hero, primário + link no card final (10.1)?
- [ ] `section-y` respeitado? Nenhum canto sem função?
- [ ] Funciona em 375px sem rolagem horizontal?

**Imagem e efeitos**
- [ ] Grão em movimento e linhas de varredura em toda a página [v0.5]?
- [ ] Spotlight do cursor nos containers interativos (só desktop) [v0.5]?
- [ ] Fotos em card com raio, de fundo no hero com véu, ou em mosaico (7.2)? Reais quando a pessoa é da Rumo; banco de imagens com a identidade escura e azul nos demais [v0.8.75]?
- [ ] Mockups fiéis ao produto real?
- [ ] Nenhum glow em logo, símbolo, ícone ou texto?
- [ ] Toda luz tem fonte quase branca e queda azul claro → ciano → transparente (nenhum círculo desfocado)?

**Movimento**
- [ ] Animações seguem a ordem de leitura e os tokens de duração e curva?
- [ ] Nada de bounce ou travamento de scroll?
- [ ] Movimento reduzido testado?

**Conteúdo**
- [ ] Um CTA primário por seção? Todo card de serviço com CTA alinhado no pé [v0.5]?
- [ ] Avaliações e depoimentos só reais, com autorização?
- [ ] Números e cases conferidos em `rumo-cowork/knowledge/rumo.md`?
- [ ] Nenhum travessão longo?

**Técnico**
- [ ] Foco visível e navegação por teclado?
- [ ] LCP < 2,5s, CLS < 0,1, 3D carregado depois do LCP?
- [ ] Logo oficial, com respiro, no canto superior esquerdo?
