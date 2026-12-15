# Medidas da referência Sterling (1440 × 900), 4ª rodada de pedidos (2026-12-14)

Pedidos do usuário ainda não aplicados: capa idêntica e animada igual; seções 2 a 7 (ver conversa).
Fonte da referência: Golos Text 400, letter-spacing -0,065em. Títulos em navy, sem cor intercalada.
O usuário quer o destaque dos títulos no azul da marca (`rumo-500`). Isso é saída B, porque no claro a regra é `rumo-700`.

## Capa (canvas WebGL2, 1405 × 770, raio 28, recuo de 10 px)
- O fundo é um shader de turbulência (domain warp com senos) e paleta em OKLab, ~4,5 fps em segundo plano. Reescrever com código próprio, sem copiar o da referência.
- Paleta em 4 cores: `#00001A`, `#0043FA`, `#00DDFF`, `#005EFF`. Para mantê-las, criar tokens na saída B.
- Parâmetros:
  - seed 689; speed 0,3; t = u_time(s) × 0,3 × speed; scale 0,1
  - turbAmp 0,6; turbFreq 0,1 (freq = 10); turbIter 7; waveFreq 3,8
  - distBias 0; dither IGN 0,08; exposure 1,1; contrast 1,1; saturation 1
- Rotação pelo seed: ângulo seed × 2,3999632.
- O loop interno tem 4 camadas (eph = i/4), com peso smoothstep(0,.5,eph) × smoothstep(1,.5,eph).
- Cálculo do valor: v = 0,5 + 0,5 × sin(length(q.yx + (a,d) × 0,2) × waveFreq + i² + seed.x). Depois, val = clamp((média − 0,3)/0,4).
- Interação: o mouse empurra o padrão. Parâmetros push 0,5, radius 1, persist 0,8. Fica num buffer separado.
- Título: 90 px, 3 linhas. Lead: 19 px, 3 linhas, 580 de largura. Botão azul `rgb(0,94,255)`.
- Card "featured case" em x 1128.
- Faixa de frases dentro da capa, embaixo (y ≈ 833): títulos de 24 px correndo.

## Seção 2 (about)
- Rótulo em x 79. A coluna de conteúdo vai de x 377 a 1362 (985 de largura).
- Avatares: 42 px, passo de 30; texto ao lado de 15 px, 2 linhas.
- h2: 55 px, 2 linhas (32 e 33 caracteres), começa em x 377.
- Parágrafo: 19 px, 630 de largura, 3 linhas, em x 377, 26 px abaixo do título.
- 3 cards de números:
  - 323 × 298, vão de 8, raio 20, fundo `#F0F8FF`, respiro de 40 nas laterais e 50 no topo
  - número 76 px; rótulo 19 px; descrição 17 px em 2 linhas; texto com 243 de largura
- Logos:
  - texto à esquerda: x 63, 19 px, 286 de largura, 2 linhas
  - logos com 29 a 38 px de altura e 87 a 155 de largura, um a cada ~210 px

## Seção 3 (serviços)
- Painel: `rgb(14,40,93)`, raio 28.
- Cabeçalho: título de 55 px em 2 linhas (19 e 19 caracteres); parágrafo de 18 px, 720 de largura, 2 linhas.
- Card: 1300 × 520 (1365 × 546 no maior), raio 20, sticky.
- Dentro do card:
  - foto de 560 × 492, raio 16, respiro de 14
  - coluna de texto começa 36 px depois da foto
  - ícone de 58 px em círculo `rgba(255,255,255,.07)`, a 38 do topo
  - h3: 44 px, 1 linha, a +110
  - parágrafo: 18 px, 480 de largura, 3 linhas, a +172
  - "What's included": 22 px, a +290
  - chips: 15 px em 3 colunas e 2 linhas, a +344 e +391
  - botão: branco, LARGURA TOTAL da coluna (660), altura 46, raio 16, texto centrado, a +444
- Fotos: executivos com fundo azul claro e ternos azuis. Gerar 4 no Magnific com esse estilo.

## Seção 4 (cases)
- Título: 48 px; linha 1 "Where strategy creates" (22 caracteres), maior que a linha 2 "real business impact" (20).
- Cards: 3, com imagem de 423 × 300; pílula escura .22 com a tag; meta de 16 px; h4 de 24 px.
- Linha cinza de 1 px `rgba(14,40,93,.12)` sob cada card, 50 px acima do botão.
- Botão "View all cases": azul `rgb(13,64,155)`, 207 × 48, raio 16, quadrado branco de 38 (raio 12) com a seta. Usuário: "Ver cases" em azul.

## Seção 5 (why)
- Painel: `#F0F8FF`, 1300 × 658, raio 28, respiro de 40.
- Foto: 578 × 578, raio 24.
- Texto: em x 745, 578 de largura.
- Usuário: rótulo um pouco abaixo do topo da foto (+60) e botão alinhado à base da foto, em azul.
- Itens: pílulas brancas de 578 × 56, raio 18, com círculo azul de 28.

## Seção 6 (processo): 4 cards
- Título: 48 px centrado, 2 linhas, 640 de largura.
- Cards: brancos com contorno, 310 × 316, raio 18, vão de 20.
- Dentro do card:
  - ícone em círculo de 54 `rgba(24,48,99,.06)`, a +30
  - fio de 180 × 1 à direita do ícone
  - título de 32 px, a +140
  - texto de 18 px em 3 ou 4 linhas
- Linha no topo (40 px acima dos cards):
  - base de 1 px a .08
  - progresso de 2 px, scaleX de 0 a 1 ligado à rolagem e suavizado: 0 com a linha a ~460 px do topo da tela, 1 com ela a ~40 px
  - 4 pontos de 13 px; cada um acende (escala .5→1, opacidade 0→1) quando o progresso chega a ele
- Plano: reduzir a história a 4 cards por era:
  - 1997
  - 2002–2009
  - 2017–2020
  - 2024–2026

## Seção 7 (who we work best with): ainda falta medir
- Painel navy em y ≈ 6727.
- Rótulo em x 759.
- Lista de setores: 55 px, x 743–773, 620 de largura.
- Card à esquerda: em x 91, com tag e texto de 19 px em 3 linhas, 400 de largura, sobre a foto.
- Falta observar a animação (troca de foto ou texto por setor, deslocamento em x).
