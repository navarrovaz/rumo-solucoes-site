# Registra a aprovação da página de IA no guia (v0.8.4) e os fatos confirmados pelo usuário na base (5.4).
import io, os
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))

# ---------- guia
p = os.path.join(raiz, 'design-system', 'design-system-site.md')
s = io.open(p, encoding='utf-8').read()
def troca(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
troca('> **Status:** v0.8.4 de 2026-11-23:', '> **Status:** v0.8.4 aprovada em 2026-11-23 (página de Inteligência Artificial revisada pelo usuário, 12.3):')
troca('tudo na evolução E39, usados na página de IA em construção local.', 'tudo na evolução E39, usados na página de Inteligência Artificial; o menu passa a apontar para ela.')
troca('\nPara as próximas páginas de serviço, o roteiro abaixo',
      '\n**Inteligência Artificial (`/servicos/inteligencia-artificial/`), aprovada na v0.8.4 (E39).** Ordem, na lógica de venda definida pelo usuário: S02 hero (luz de cima, grade, marcas nos cantos, esfera de partículas com "AI" que se forma ao carregar, título embaixo à esquerda alinhado pelo topo com o texto e o CTA, faixa `.tech` com as ferramentas num bloco escuro com divisórias) → S03 frase de efeito e três números de mercado com fonte → S04 três cards de área que funcionam como abas (o selecionado com borda animada na cor da área, ciano, verde ou violeta; os outros esmaecidos e com micropulos) → S04 os agentes da área escolhida em acordeão de cards, o aberto com borda animada na cor da área → S05 como trabalhamos em quatro cards de etapa com "o que você recebe" → S14 consultoria com a ampulheta de pixels da Home por trás do card no padrão do CTA final da Home → S13 perguntas frequentes. Ícones no padrão da Terceirização (disco escuro com aro e ícone na cor do contexto). Números de mercado só com fonte citada; nada de soluções próprias (Sófi, recrutador) nem de números institucionais repetidos.\n\nPara as próximas páginas de serviço, o roteiro abaixo')
troca('Na v0.8.3, só a Terceirização tem página; os demais itens apontam para a Home (E38) |',
      'Na v0.8.3, só a Terceirização tem página; os demais itens apontam para a Home (E38). Na v0.8.4, Inteligência Artificial também tem página (E39) |')
io.open(p, 'w', encoding='utf-8').write(s)

# ---------- base (submódulo): agentes e ferramentas confirmados pelo usuário
p = os.path.join(raiz, 'rumo-cowork', 'knowledge', 'rumo.md')
b = io.open(p, encoding='utf-8').read()
a = '* **Stack de IA:** n8n, Python, GPT-4, Claude, Gemini, Evolution API, Redis, PostgreSQL.'
assert b.count(a) == 1
b = b.replace(a, a + '''

**Agentes oferecidos por área (usuário, 2026-11-23, texto da página de IA do site):**

| Área | Agente | O que faz |
|:---|:---|:---|
| Vendas e marketing | Agente Qualificador 24/7 | Converte leads via WhatsApp e Voz, entregando clientes prontos para o time comercial |
| Vendas e marketing | Agente de Social Selling | Prospecção e engajamento automático no Instagram de forma humanizada e contínua |
| Vendas e marketing | Agente de Precificação Dinâmica | Otimiza o valor de produtos e serviços em tempo real com base em dados e comportamento de mercado |
| Vendas e marketing | Agente de Marketing Preditivo | Cria e testa centenas de anúncios com foco em máxima conversão |
| Operações e processos | Agente de RPA Cognitivo | Automatiza tarefas repetitivas lendo e interpretando documentos e e-mails complexos |
| Operações e processos | Agente de Suporte "Nível Humano" | Atende com empatia, memória e contexto, reproduzindo a qualidade do seu melhor atendente |
| Operações e processos | Agente de Recrutamento | Realiza triagem de currículos e conduz entrevistas iniciais automaticamente |
| Operações e processos | Agente de Análise Contratual | Lê PDFs jurídicos e responde dúvidas sobre cláusulas e termos contratuais |
| Inteligência e decisão | Agente de Análise Preditiva | Antecipação de churn, demanda de mercado e comportamento do cliente (LTV) |
| Inteligência e decisão | Agente de Análise de Sentimento | Monitora a reputação da marca nas redes e analisa emoções em tempo real |
| Inteligência e decisão | Agente "Jarvis" de BI | Permite conversar com os dados da empresa e gerar relatórios em linguagem natural (atenção: "Jarvis" é marca de terceiros) |
| Inteligência e decisão | Agente de Segurança | Detecta fraudes e comportamentos suspeitos automaticamente |

**Ferramentas exibidas na página de IA (usuário, 2026-11-23):** n8n, Google Drive, JSON, Gemini, ChatGPT, Outlook, DeepSeek, GitHub, AWS, Claude Code, GitHub Copilot e Cursor.

**Números de mercado usados na página de IA (pesquisa externa, 2026-11-23, não são números da Rumo):** 88% das empresas usam IA em pelo menos uma área (McKinsey, The State of AI 2025); 17% das empresas brasileiras usam aplicações de IA (Cetic.br, TIC Empresas 2025, confirmar no relatório); 80% dos atendimentos de rotina devem ser resolvidos por agentes de IA até 2029 (previsão do Gartner, 2025).''')
io.open(p, 'w', encoding='utf-8').write(b)
print('ok')
