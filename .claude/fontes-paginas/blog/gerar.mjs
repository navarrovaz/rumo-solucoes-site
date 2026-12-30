// Blog (2026-12-16): gera blog/<slug>/index.html para cada artigo da lista, no modelo do blog (modelo.mjs, guia 12.6).
// Os textos vêm dos .md aprovados em "Artigos Linkedin - BLOG/output/" (pasta privada rumo-cowork); nada do .md é copiado para cá.
//
// Artigo novo: (1) artigo aprovado na etapa 1; (2) capa 16:9 em assets/blog/<slug>/capa.webp (1600 × 900) e capa-og.jpg (1200 × 675);
// (3) fotos e vídeos do texto, se houver, em assets/blog/<slug>/ (sintaxe no topo de modelo.mjs); (4) uma entrada na lista abaixo; (5) rodar:
//   node .claude/fontes-paginas/blog/gerar.mjs <raiz do repositório> [pasta dos artigos]
// A pasta dos artigos é, por padrão, rumo-cowork/Artigos Linkedin - BLOG/output dentro do repositório.
// Campos: slug (endereço, sem a data), arquivo (.md; a data de publicação é a do nome do arquivo, AAAA-MM-DD), tema (chave de TEMAS
// em modelo.mjs),
// resumo (até ~160 caracteres: aparece no cabeçalho, no Google e no LinkedIn) e capaAlt (descrição da capa).
import { join } from 'node:path';
import { lerArtigo, gerarArtigo, gerarHub } from './modelo.mjs';

const ARTIGOS = [
  {
    slug: 'retrospectiva-2026-rumo-a-2027',
    arquivo: '2026-12-30-retrospectiva-2026-rumo-a-2027.md',
    tema: 'rumo',
    resumo: 'O ano da Rumo em 2026: cultura, Rumo em Movimento, quarto ano no GPTW, agentes de IA, PriceFleet, SGAE, ISO 9001 e o que esperamos de 2027.',
    capaAlt: 'Colagem de fotos da Rumo em 2026: troféus do Great Place to Work, o time no estande do Minas Summit e a equipe reunida na trilha do Rumo em Movimento',
  },
  {
    slug: 'outsourcing-de-ti-o-que-e',
    arquivo: '2026-09-28-outsourcing-de-ti-o-que-e.md',
    tema: 'outsourcing',
    resumo: 'Outsourcing de TI sem tecniquês: o que é, os cinco problemas que ele resolve, quando não é para você e o que perguntar antes de contratar.',
    capaAlt: 'Escritório escuro de madrugada: cadeira vazia diante de dois monitores com um alerta no painel de monitoramento e um celular tocando na mesa',
  },
  {
    slug: 'rag-fine-tuning-mcp-vibe-coding',
    arquivo: '2026-09-25-rag-fine-tuning-mcp-vibe-coding.md',
    tema: 'ia',
    resumo: 'Por que a IA gera código "quase certo" e como RAG, fine-tuning e MCP entregam ao modelo o contexto do seu projeto, com custos e riscos diferentes.',
    capaAlt: 'Notebook preto aberto à noite com um editor de código e um painel de assistente de IA, ao lado de um caderno aberto com diagramas e anotações',
  },
];

const raiz = process.argv[2] || '.';
const pasta = process.argv[3] || join(raiz, 'rumo-cowork', 'Artigos Linkedin - BLOG', 'output');
const todos = ARTIGOS.map(a => ({ ...lerArtigo(join(pasta, a.arquivo), a.slug), ...a })).sort((x, y) => y.data.localeCompare(x.data));
for (const a of todos) gerarArtigo(raiz, a, todos);
gerarHub(raiz, todos); // blog/index.html, a página com a lista
