# Guia v0.8.6: demonstração da página de IA num card dark, com o WhatsApp Web em tela cheia (2.10) e o RD Station CRM (2.11).
import io, os
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
p = os.path.join(raiz, 'design-system', 'design-system-site.md')
s = io.open(p, encoding='utf-8').read()

def troca(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

# 2.10: além do celular, a tela cheia do WhatsApp Web, dentro do card dark
troca('### 2.10 Interface do WhatsApp nas ilustrações [v0.8.4]\n\nPara ilustrar conversas de agentes de IA, a página de Inteligência Artificial usa o modelo real do WhatsApp (tema claro) dentro de um celular ilustrado, por decisão do usuário (E39): o preto sobre preto não dava impacto e confundia a conversa com o texto da página. As cores valem só dentro do celular (`.wa`); fora dele o site segue a paleta Rumo.',
      '### 2.10 Interface do WhatsApp nas ilustrações [v0.8.4, v0.8.6]\n\nPara ilustrar conversas de agentes de IA, a página de Inteligência Artificial usa o modelo real do WhatsApp (tema claro), por decisão do usuário (E39): o preto sobre preto não dava impacto e confundia a conversa com o texto da página. Desde a v0.8.6 (E41) a interface é a do WhatsApp Web em tela cheia (`.wweb`: lista de conversas à esquerda, conversa à direita), como um mockup fiel (7.5); o branco é a própria tela, nunca um card branco vazio (1.5). As cores valem só dentro da tela; fora dela o site segue a paleta Rumo.')
troca('| `wa-saida` | `#D9FDD3` | Balão de quem envia (o cliente) |', '| `wa-saida` | `#D9FDD3` | Balão de quem envia. Na tela cheia, a tela é da empresa: o verde é o agente de IA |')
troca('| `wa-entrada` | `#FFFFFF` | Balão recebido (o agente), avatar e campo de mensagem |', '| `wa-entrada` | `#FFFFFF` | Balão recebido (na tela cheia, o cliente), painéis, avatar e campo de mensagem |')
troca('- O card de destaque que contém o celular usa o degradê ciano da marca (`rumo-400` → `brand` → `rumo-700`) com texto `on-brand`.',
      '- A tela fica num card dark (`ink-925` → `ink-950`, sem contorno, `radius-panel`, padding 40px) junto com o título da seção e o seletor "WhatsApp · CRM" [v0.8.6, E41]. O degradê ciano do card antigo saiu.\n'
      '- A conversa roda em loop: "digitando…" no cabeçalho antes da mensagem do cliente, a resposta do agente digitada no campo, tiques cinza que ficam azuis e o selo de não lida antes de abrir a próxima conversa. Pausa fora da tela; com movimento reduzido, a primeira conversa aparece pronta.\n\n'
      '### 2.11 Interface do RD Station CRM na demonstração [v0.8.6]\n\n'
      'Na mesma demonstração da página de IA, depois da conversa de vendas, a tela passa para o funil de negociações do RD Station CRM (hoje RD Vendas), integração confirmada pelo usuário em 2026-11-24 e registrada em `rumo-cowork/knowledge/rumo.md` (5.4). Um cursor com a etiqueta "Agente de IA" (seta `brand`, etiqueta `ink-950`, no padrão dos cursores da M19) cria a negociação, preenche os campos, arrasta o card de "Sem contato" para "Apresentação" e cria a tarefa da reunião (E41). Cores lidas das telas que a própria RD Station publica; valem só dentro da tela (`.rdc`).\n\n'
      '| Token | Valor | Uso |\n|---|---|---|\n'
      '| `rd-primaria` | `#16C7D1` | Botão Criar, Salvar, aba ativa, filtro, etiqueta "Em andamento" |\n'
      '| `rd-fundo` | `#FBFCFC` | Fundo da tela |\n'
      '| `rd-superficie` | `#FFFFFF` | Barra do topo, cards, painel lateral |\n'
      '| `rd-coluna` | `#EDEFF2` | Fundo das colunas do funil |\n'
      '| `rd-controle` | `#E2E5E9` | Contornos, botão "Criar tarefa", total da coluna |\n'
      '| `rd-nova` | `#4C6CBB` | Etiqueta "Nova" e avatar do usuário |\n'
      '| `rd-texto` | `#212429` | Textos e aviso de tarefa criada |\n'
      '| `rd-meta` | `#636E7C` | Textos secundários e ícones |\n\n'
      'Regras:\n\n'
      '- O logo da RD Station não aparece; a interface é reproduzida só para o visitante reconhecer o CRM.\n'
      '- Negociações, empresas e valores são ilustrativos, cobertos pela nota "Conversas e dados ilustrativos".\n'
      '- Em telas estreitas, só as colunas "Sem contato" e "Apresentação" aparecem.')

troca('| **S06** | Destaque Rumo AI | Título + demonstração | Escura | Luz direcional, dot grid |',
      '| **S06** | Destaque Rumo AI [v0.8.6] | Título + demonstração. Na página de IA: card dark com o WhatsApp Web e o RD Station CRM em tela cheia, um por vez, em loop (2.10, 2.11) | Escura | Luz direcional, dot grid |')

troca('→ S03 frase de efeito e três números de mercado com fonte → S04 três cards de área',
      '→ S03 frase de efeito e três números de mercado com fonte → S06 demonstração "Na prática" (v0.8.6, E41): card dark com o WhatsApp Web e o RD Station CRM em sequência → S04 três cards de área')

i = s.index('| E40 |'); j = s.index('\n', i)
s = s[:j] + ('\n| E41 | Demonstração da página de IA [v0.8.6] | WhatsApp só dentro de um celular ilustrado, num card de degradê ciano (2.10); nenhum card branco sobre o preto (1.5) | '
             'Card dark com o WhatsApp Web em tela cheia (mockup fiel, 7.5) e, em sequência, o RD Station CRM com o cursor do agente operando o funil; tokens `rd-*` (2.11) | '
             'Pedido do usuário em 2026-11-24: destacar a demonstração num card dark e mostrar a IA mexendo no CRM; integração com a RD Station confirmada por ele |') + s[j:]

i = s.index('> **Status:** v0.8.5 de 2026-11-24')
s = s[:i] + ('> **Status:** v0.8.6 de 2026-11-24: demonstração da página de IA num card dark, com o WhatsApp Web em tela cheia e o RD Station CRM em sequência (2.10, 2.11, S06), evolução E41. '
             'v0.8.5 de 2026-11-24') + s[i + len('> **Status:** v0.8.5 de 2026-11-24'):]
io.open(p, 'w', encoding='utf-8').write(s)

for nome, a, b in [('README.md', 'design system do site (v0.8.5)', 'design system do site (v0.8.6)'),
                   ('index.html', 'design system v0.8.5. */', 'design system v0.8.6. */')]:
    q = os.path.join(raiz, nome); t = io.open(q, encoding='utf-8').read()
    assert t.count(a) == 1, nome
    io.open(q, 'w', encoding='utf-8').write(t.replace(a, b))
for q in [os.path.join(raiz, '.claude', 'fontes-paginas', 'ia', 'montar.py'), os.path.join(raiz, '.claude', 'fontes-paginas', 'terceirizacao', 'modelo.html')]:
    t = io.open(q, encoding='utf-8').read()
    io.open(q, 'w', encoding='utf-8').write(t.replace('design system v0.8.5', 'design system v0.8.6').replace('visibility 0s linear var(--dur-slow)', 'visibility var(--dur-instant) linear var(--dur-slow)'))

# base: integração com a RD Station (dentro do submódulo)
q = os.path.join(raiz, 'rumo-cowork', 'knowledge', 'rumo.md'); t = io.open(q, encoding='utf-8').read()
a = '**Ferramentas exibidas na página de IA (usuário, 2026-11-23):** n8n, Google Drive, JSON, Gemini, ChatGPT, Outlook, DeepSeek, GitHub, AWS, Claude Code, GitHub Copilot e Cursor.'
assert t.count(a) == 1
t = t.replace(a, a + '\n\n**Integração com CRM (usuário, 2026-11-24):** a Rumo integra os agentes de IA ao RD Station CRM (hoje RD Vendas). A página de IA mostra um agente que atende no WhatsApp, registra a negociação no CRM, move o card no funil e agenda a reunião.')
io.open(q, 'w', encoding='utf-8').write(t)
print('ok')
