# Documenta no guia (v0.8.4) as cores do WhatsApp e a exceção de loop do card de destaque da página de IA.
import io, os
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
p = os.path.join(raiz, 'design-system', 'design-system-site.md')
s = io.open(p, encoding='utf-8').read()

def troca(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

secao = '''### 2.10 Interface do WhatsApp nas ilustrações [v0.8.4]

Para ilustrar conversas de agentes de IA, a página de Inteligência Artificial usa o modelo real do WhatsApp (tema claro) dentro de um celular ilustrado, por decisão do usuário (E39): o preto sobre preto não dava impacto e confundia a conversa com o texto da página. As cores valem só dentro do celular (`.wa`); fora dele o site segue a paleta Rumo.

| Token | Valor | Uso |
|---|---|---|
| `wa-cabecalho` | `#008069` | Barra do contato e botão de enviar |
| `wa-fundo` | `#EFEAE2` | Fundo da conversa |
| `wa-saida` | `#D9FDD3` | Balão de quem envia (o cliente) |
| `wa-entrada` | `#FFFFFF` | Balão recebido (o agente), avatar e campo de mensagem |
| `wa-texto` | `#111B21` | Texto dos balões |
| `wa-meta` | `#667781` | Horário e aviso de data |
| `wa-check` | `#53BDEB` | Confirmação de leitura |

Regras:

- Nomes, pedidos e números das conversas são ilustrativos e o bloco leva a nota "Conversas ilustrativas".
- O logo do WhatsApp não aparece; a interface é reproduzida só para o visitante reconhecer o canal.
- O card de destaque que contém o celular usa o degradê ciano da marca (`rumo-400` → `brand` → `rumo-700`) com texto `on-brand`.

## 3. Tipografia'''
troca('\n## 3. Tipografia', '\n' + secao)

troca('- loops chamativos perto de texto de leitura;',
      '- loops chamativos perto de texto de leitura. **Exceção [v0.8.4]:** o celular com WhatsApp do card de destaque da página de IA percorre as conversas em loop, por pedido do usuário (E39); o loop pausa fora da tela e com o cursor sobre o card, e com movimento reduzido mostra uma conversa parada;')

i = s.index('| E39 |'); j = s.index('\n', i)
s = s[:j].rstrip(' |') + '. Na mesma versão, as cores reais do WhatsApp para ilustrar conversas (2.10) e o loop do celular no card de destaque como exceção à 9.5 | Pedido do usuário em 2026-11-23 |' + s[j:]
s = s.replace('Três cores oficiais novas (Google Drive, Outlook, DeepSeek) e marcas de cor escura em branco, para a faixa de ferramentas no hero da página de Inteligência Artificial | Pedido do usuário em 2026-11-23. Na mesma versão',
              'Três cores oficiais novas (Google Drive, Outlook, DeepSeek) e marcas de cor escura em branco, para a faixa de ferramentas no hero da página de Inteligência Artificial. Na mesma versão', 1)

troca('regra para marcas de cor escura (2.7, evolução E39), usados na página de IA em construção local.',
      'regra para marcas de cor escura (2.7), interface do WhatsApp nas ilustrações de conversa (2.10) e exceção de loop para o celular do card de destaque (9.5), tudo na evolução E39, usados na página de IA em construção local.')
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
