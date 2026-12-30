// Modelo do blog (2026-12-16, guia 12.6). Cada artigo aprovado no projeto "Artigos Linkedin - BLOG" vira blog/<slug>/index.html
// no mesmo formato: cabeçalho preto na largura do grid (tema, título, resumo, data, tempo de leitura e compartilhamento)
// → capa 16:9 na passagem do preto para o branco → corpo claro no tom neutro, na largura do grid, com o índice "Neste artigo"
// recolhível no topo → fontes → compartilhamento → avaliação de 1 a 5 estrelas → comentários com moderação
// → artigos relacionados (cinza) → card final do padrão do site, com o chamado do serviço ligado ao tema.
// Do .md só entram o título (# ), a seção "## ARTIGO" e as fontes de "## FONTES UTILIZADAS" (sem as linhas "Sustenta:" nem a
// "Fonte interna"). Cabeçalho editorial e "OBSERVAÇÕES EDITORIAIS" ficam de fora. O .md nunca é copiado para o repositório:
// o gerador lê da pasta privada e grava só o HTML. A data de publicação é a do nome do arquivo (AAAA-MM-DD-...).
//
// Mídia no meio do texto, um bloco (parágrafo) por mídia:
//   ![Descrição da foto](foto.webp "Legenda opcional")        foto em assets/blog/<slug>/
//   ![Descrição](foto-1.webp) e ![Descrição](foto-2.webp) em linhas seguidas, no mesmo bloco: galeria lado a lado
//   ![Descrição do vídeo](video.mp4 "Legenda opcional")        vídeo em assets/blog/<slug>/ (mp4 ou webm), com controles
//   https://www.youtube.com/watch?v=...  ou  ![Legenda](https://youtu.be/...)   vídeo do YouTube (sem cookies) ou do Vimeo
import { readFileSync, writeFileSync, mkdirSync, rmSync } from 'node:fs';
import { join, dirname, basename } from 'node:path';
import { aplicarPadrao } from '../padrao/padrao.mjs';

export const BASE = 'https://rumosolucoes.com/'; // endereço oficial do site (2026-12-18, troca do site no Azure)
// Serviço que guarda avaliações e comentários (Supabase, ver supabase.sql). Vazio: as duas seções só aparecem no teste local
// (localhost), gravando no navegador; no site publicado ficam escondidas até o serviço ser ligado. A chave é a pública: "publishable" (sb_publishable_...) ou a antiga "anon".
export const API = { url: 'https://rsiyubuzpjibtibfxgoy.supabase.co', chave: 'sb_publishable_Z--mcoGQ9GEVe8BbxRZTJg_kq1kGHLx' }; // projeto rumo-blog (2026-12-16)
const MAIL = 'mailto:comercial@rumosolucoes.com?subject=';
const I = d => `<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
const SETA = I('<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>');
const VOLTA = I('<path d="M19 12H5"/><path d="m12 19-7-7 7-7"/>');
const LINK = I('<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>');
const LINKEDIN = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" style="fill:currentColor;stroke:none"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.1c0-1.22-.02-2.78-1.7-2.78-1.7 0-1.96 1.33-1.96 2.7V21h-4z"/></svg>';
const INSTAGRAM = I('<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" style="fill:currentColor"/>');
const ESTRELA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2.8 2.83 5.73 6.32.92-4.58 4.46 1.08 6.3L12 17.24l-5.65 2.97 1.08-6.3-4.58-4.46 6.32-.92z"/></svg>';

// temas: nome que aparece no cartão e o card final que leva ao serviço ligado ao assunto
export const TEMAS = {
  outsourcing: {
    nome: 'Outsourcing de TI',
    cta: { id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
      titulo: 'Precisa reforçar o time <span class="ac">sem parar a operação?</span>',
      texto: 'Conte quais perfis você precisa. Um especialista da Rumo avalia o cenário e indica o formato certo: profissional alocado, squad ou sustentação.',
      primario: ['Falar com um especialista', MAIL + 'Outsourcing%20de%20TI%20(blog)'], secundario: ['Conheça a Terceirização', '../../servicos/terceirizacao/'] },
  },
  ia: {
    nome: 'Inteligência Artificial',
    cta: { id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
      titulo: 'IA que entende <span class="ac">o seu negócio.</span>',
      texto: 'Conte o processo que você quer automatizar. Um especialista da Rumo mostra onde a IA ajuda e como ela se conecta aos seus sistemas.',
      primario: ['Falar com um especialista', MAIL + 'Intelig%C3%AAncia%20Artificial%20(blog)'], secundario: ['Conheça Inteligência Artificial', '../../servicos/inteligencia-artificial/'] },
  },
  software: {
    nome: 'Softwares e Aplicativos',
    cta: { id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
      titulo: 'Pronto para tirar o seu projeto <span class="ac">do papel?</span>',
      texto: 'Conte o que você precisa. Antes da proposta, um especialista da Rumo faz um diagnóstico gratuito do seu projeto.',
      primario: ['Solicitar proposta', MAIL + 'Software%20ou%20aplicativo%20(blog)'], secundario: ['Conheça Softwares e Aplicativos', '../../servicos/softwares-e-aplicativos/'] },
  },
  infraestrutura: {
    nome: 'Infraestrutura e Cibersegurança',
    cta: { id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
      titulo: 'Comece por um <span class="ac">diagnóstico gratuito.</span>',
      texto: 'Um especialista avalia a sua infraestrutura e indica o que precisa de atenção, sem custo e sem compromisso.',
      primario: ['Solicitar diagnóstico gratuito', MAIL + 'Infraestrutura%20(blog)'], secundario: ['Conheça Infraestrutura', '../../servicos/infraestrutura/'] },
  },
  rumo: {
    nome: 'Rumo Soluções',
    cta: { id: 'contato', hid: 'ctT', olho: 'Vamos conversar',
      titulo: 'Vamos escrever <span class="ac">o próximo capítulo juntos?</span>',
      texto: 'Conte o desafio da sua empresa. Um especialista da Rumo indica o caminho: outsourcing de TI, software, agentes de IA ou infraestrutura.',
      primario: ['Falar com um especialista', MAIL + 'Blog%20da%20Rumo'], secundario: ['Conheça a Rumo', '../../sobre/'] },
  },
};

// ---------------------------------------------------------------- leitura do .md
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const attr = s => esc(s).replace(/"/g, '&quot;');
export const idDe = t => t.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const dominio = u => { try { return new URL(u).hostname.replace(/^www\./, ''); } catch { return u; } };

// trechos em linha: negrito, itálico, links [texto](url) e endereços soltos
function linha(t) {
  const urls = [];
  t = t.replace(/\[([^\]]+)\]\((https?:[^)\s]+)\)/g, (_, x, u) => { urls.push([x, u]); return `\u0000${urls.length - 1}\u0000`; })
       .replace(/https?:\/\/[^\s|)]+[^\s|).,;]/g, u => { urls.push([dominio(u), u]); return `\u0000${urls.length - 1}\u0000`; });
  t = esc(t).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>').replace(/(^|[^*])\*([^*\s][^*]*?)\*/g, '$1<em>$2</em>');
  return t.replace(/\u0000(\d+)\u0000/g, (_, i) => `<a href="${attr(urls[i][1])}" target="_blank" rel="noopener">${esc(urls[i][0])}</a>`);
}

// ---------------------------------------------------------------- mídia
const RX_MIDIA = /^!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)\s*$/;
const RX_YT = /(?:youtube\.com\/(?:watch\?(?:.*&)?v=|shorts\/|embed\/)|youtu\.be\/)([\w-]{11})/;
const RX_VIMEO = /vimeo\.com\/(?:video\/)?(\d+)/;
const ehMidia = l => RX_MIDIA.test(l.trim()) || (/^https?:\S+$/.test(l.trim()) && (RX_YT.test(l) || RX_VIMEO.test(l)));
function midia(l, pasta) {
  let alt = '', src = l.trim(), leg = '';
  const m = src.match(RX_MIDIA); if (m) [, alt, src, leg = ''] = m;
  const cap = leg ? `<figcaption>${linha(leg)}</figcaption>` : '';
  const yt = src.match(RX_YT), vm = src.match(RX_VIMEO);
  if (yt || vm) {
    const u = yt ? `https://www.youtube-nocookie.com/embed/${yt[1]}?rel=0` : `https://player.vimeo.com/video/${vm[1]}?dnt=1`;
    return `<figure class="bl-fig bl-fig--video"><div class="bl-emb"><iframe src="${u}" title="${attr(alt || leg || 'Vídeo')}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe></div>${cap || (alt ? `<figcaption>${linha(alt)}</figcaption>` : '')}</figure>`;
  }
  const url = /^(https?:|\/)/.test(src) ? src : pasta + src;
  if (/\.(mp4|webm|mov)$/i.test(src)) return `<figure class="bl-fig"><video src="${attr(url)}" controls playsinline preload="metadata" aria-label="${attr(alt)}"></video>${cap}</figure>`;
  return `<figure class="bl-fig"><img src="${attr(url)}" alt="${attr(alt)}" loading="lazy" decoding="async">${cap}</figure>`;
}

// corpo do artigo: parágrafos, intertítulos (### vira h2 na página, o título é o h1), listas, citações e mídia
function blocos(md, pasta) {
  const out = [], toc = [];
  for (const b of md.split(/\n\s*\n/).map(x => x.trim()).filter(Boolean)) {
    if (/^-{3,}$/.test(b)) continue;
    const h = b.match(/^#{2,4}\s+(.+)$/);
    if (h) { const id = idDe(h[1]); toc.push([id, h[1]]); out.push(`<h2 id="${id}">${linha(h[1])}</h2>`); continue; }
    const ls = b.split('\n');
    if (ls.every(ehMidia)) { out.push(ls.length > 1 ? `<div class="bl-galeria">${ls.map(l => midia(l, pasta)).join('')}</div>` : midia(ls[0], pasta)); continue; }
    // tabela: linhas com | ... |, a segunda linha é o separador (|:---|)
    if (ls.length > 1 && ls.every(l => /^\s*\|.*\|\s*$/.test(l)) && /^\s*\|[\s:|-]+\|\s*$/.test(ls[1])) {
      const cel = l => l.trim().replace(/^\||\|$/g, '').split('|').map(c => linha(c.trim()));
      out.push(`<div class="bl-tab"><table><thead><tr>${cel(ls[0]).map(c => `<th scope="col">${c}</th>`).join('')}</tr></thead><tbody>${ls.slice(2).map(l => `<tr>${cel(l).map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`); continue;
    }
    if (ls.every(l => /^\s*[*-]\s+/.test(l))) { out.push(`<ul>${ls.map(l => `<li>${linha(l.replace(/^\s*[*-]\s+/, ''))}</li>`).join('')}</ul>`); continue; }
    if (ls.every(l => /^\s*\d+\.\s+/.test(l))) { out.push(`<ol>${ls.map(l => `<li>${linha(l.replace(/^\s*\d+\.\s+/, ''))}</li>`).join('')}</ol>`); continue; }
    if (ls.every(l => /^>\s?/.test(l))) { out.push(`<blockquote><p>${linha(ls.map(l => l.replace(/^>\s?/, '')).join(' '))}</p></blockquote>`); continue; }
    const p = linha(ls.join(' '));
    // parágrafo que abre com um rótulo em negrito terminado em dois-pontos ("Como o outsourcing ajuda:") vira destaque
    out.push(/^<strong>[^<]+:<\/strong>/.test(p) ? `<p class="bl-dest">${p}</p>` : `<p>${p}</p>`);
  }
  return { html: out.join('\n'), toc };
}

export function lerArtigo(arquivo, slug) {
  const md = readFileSync(arquivo, 'utf8').replace(/\r\n/g, '\n');
  const titulo = (md.match(/^#\s+(.+)$/m) || [])[1];
  const data = (basename(arquivo).match(/^(\d{4}-\d{2}-\d{2})/) || [])[1];
  const a = md.indexOf('\n## ARTIGO'); if (!titulo || a < 0) throw new Error('sem título ou sem "## ARTIGO": ' + arquivo);
  const fimArt = md.slice(a + 10).search(/\n## /);
  const texto = md.slice(a + 10, fimArt < 0 ? undefined : a + 10 + fimArt);
  const fontes = [];
  const f = md.indexOf('\n## FONTES');
  if (f >= 0) {
    let bloco = md.slice(f + 1).replace(/^## [^\n]*\n/, '');
    const fim = bloco.search(/\n## |\n\*\*Fonte interna/); if (fim >= 0) bloco = bloco.slice(0, fim);
    for (const it of bloco.split(/\n(?=\d+\.\s)/)) {
      const l = it.split('\n').filter(x => x.trim() && !/^\s*Sustenta:/i.test(x) && !/^-{3,}$/.test(x.trim()));
      if (/^\d+\.\s/.test(l[0] || '')) fontes.push(linha(l.map(x => x.trim()).join(' ').replace(/^\d+\.\s+/, '').replace(/\s*\|\s*/g, ' · ').replace(/\s+—\s+/g, ', ')));
    }
  }
  const { html, toc } = blocos(texto, `../../assets/blog/${slug}/`);
  const palavras = texto.replace(/!\[[^\]]*\]\([^)]*\)/g, ' ').replace(/[#*>\-|]/g, ' ').split(/\s+/).filter(Boolean).length;
  return { titulo, data, html, toc, fontes, minutos: Math.max(1, Math.round(palavras / 220)) };
}

// ---------------------------------------------------------------- base visual (a mesma das páginas de produto)
function base(raiz) {
  const sw = readFileSync(join(raiz, 'servicos', 'softwares-e-aplicativos', 'index.html'), 'utf8').replace(/\r\n/g, '\n')
    .replace(/<style data-padrao>[\s\S]*?<\/style>\n?/, '').replace(/<script data-padrao>[\s\S]*?<\/script>\n?/, '');
  const trecho = (ini, fim, comFim = false) => {
    const a = sw.indexOf(ini), b = sw.indexOf(fim, a + ini.length);
    if (a < 0 || b < 0) throw new Error('trecho não encontrado: ' + ini);
    return sw.slice(a, comFim ? b + fim.length : b);
  };
  // menu e rodapé: o artigo fica em blog/<slug>/, na mesma profundidade dos serviços; o link Blog passa a levar ao blog
  const links = h => h
    .replaceAll('href="./" aria-current="page"', 'href="../../servicos/softwares-e-aplicativos/"')
    .replaceAll('href="../infraestrutura/"', 'href="../../servicos/infraestrutura/"')
    .replaceAll('href="../../blog/">Blog', 'href="../">Blog');
  return {
    css: trecho(':root{color-scheme:dark}', '/* ---------- S02 · hero') + '\n' + trecho('/* ---------- rodapé', '/* ---------- responsivo'),
    // desde a E112 o otimizador grava os dados estruturados antes do </head>; o corpo começa no <body>
    corpo: trecho('<body>', '<header class="nav"').replace('<body>', ''),
    menu: links(trecho('<header class="nav"', '<main id="top">').trimEnd()),
    rodape: links(trecho('<footer>', '</footer>', true)),
    js: trecho('<script src="https://cdn.jsdelivr.net/npm/lenis', '/* ---------- hero: a luz de cima'),
  };
}

const dataBR = d => new Date(d + 'T12:00:00-03:00').toLocaleDateString('pt-BR', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'America/Sao_Paulo' });
const meta = a => `<time datetime="${a.data}">${dataBR(a.data)}</time><i aria-hidden="true"></i><span>${a.minutos} min de leitura</span>`;

// cartão de artigo do guia (10.6): imagem 16:9 → tema → título → data e tempo de leitura
export const cartao = (a, pre) => `<a class="bl-card" href="${pre}${a.slug}/"><figure><img src="${pre}../assets/blog/${a.slug}/capa.webp" width="1600" height="900" alt="" loading="lazy" decoding="async"></figure><span class="bl-tema">${TEMAS[a.tema].nome}</span><h3>${esc(a.titulo)}</h3><span class="bl-meta">${meta(a)}</span></a>`;

// ---------------------------------------------------------------- página do artigo
export function gerarArtigo(raiz, a, todos) {
  const B = base(raiz), T = TEMAS[a.tema]; if (!T) throw new Error('tema desconhecido: ' + a.tema);
  const url = BASE + 'blog/' + a.slug + '/';
  const rel = todos.filter(o => o.slug !== a.slug).sort((x, y) => (y.tema === a.tema) - (x.tema === a.tema) || y.data.localeCompare(x.data)).slice(0, 3);
  const partilha = cls => `<div class="bl-share ${cls}"><span class="bl-rot">Compartilhe</span>`
    + `<a class="bl-bt" href="https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(url)}" target="_blank" rel="noopener" aria-label="Compartilhar no LinkedIn">${LINKEDIN}</a>`
    + `<button class="bl-bt" type="button" data-stories aria-label="Compartilhar nos Stories do Instagram">${INSTAGRAM}</button>`
    + `<button class="bl-bt" type="button" data-copiar aria-label="Copiar o link do artigo">${LINK}</button><span class="bl-ok" role="status" aria-live="polite"></span></div>`;
  const ld = { '@context': 'https://schema.org', '@type': 'BlogPosting', headline: a.titulo, description: a.resumo, image: BASE + `assets/blog/${a.slug}/capa-og.jpg`,
    datePublished: a.data, dateModified: a.data, inLanguage: 'pt-BR', mainEntityOfPage: url,
    author: { '@type': 'Organization', name: 'Rumo Soluções' }, publisher: { '@type': 'Organization', name: 'Rumo Soluções', url: BASE } };

  const main = `<main id="top" data-artigo="${a.slug}" data-url="${url}" data-titulo="${attr(a.titulo)}" data-tema="${attr(T.nome)}">
<span class="bl-prog" id="blProg" aria-hidden="true"></span>

<!-- S02 · Cabeçalho do artigo (12.6): volta ao blog, tema, título e resumo na largura do grid; data, tempo de leitura e compartilhamento -->
<section class="bl-h" aria-labelledby="hT">
  <div class="wrap">
    <a class="bl-volta rv" href="../">${VOLTA} Blog</a>
    <span class="micro-l rv">${T.nome}</span>
    <h1 class="bl-t rv" id="hT">${esc(a.titulo)}</h1>
    <p class="bl-l rv">${esc(a.resumo)}</p>
    <div class="bl-hb rv"><p class="bl-meta">Publicado em ${meta(a)}</p>${partilha('bl-share--topo')}</div>
  </div>
</section>

<!-- S16 · Capa na passagem do preto para o branco -->
<div class="bl-ponte"><div class="wrap"><figure class="bl-capa rv"><img src="../../assets/blog/${a.slug}/capa.webp" width="1600" height="900" alt="${attr(a.capaAlt)}" fetchpriority="high" decoding="async"></figure></div></div>

<!-- S16 · Corpo do artigo (12.6): índice recolhível no topo e o texto na largura do grid -->
<section class="bl-corpo" data-surface="light" aria-label="Artigo">
  <div class="wrap">
    <details class="bl-ind"><summary><span>Neste artigo</span><span class="bl-ind-n">${a.toc.length} tópicos</span></summary>
      <ol>${a.toc.map(([id, t]) => `<li><a href="#${id}">${esc(t)}</a></li>`).join('')}</ol>
    </details>
    <article class="bl-txt">
${a.html}
${a.fontes.length ? `<div class="bl-fontes"><h2 id="fnT">Fontes</h2><ol>${a.fontes.map(f => `<li>${f}</li>`).join('')}</ol></div>` : ''}
    </article>
    ${partilha('bl-share--fim')}

    <div class="bl-av" id="avaliar" hidden>
      <div class="bl-av-t"><h2>Avalie este artigo</h2><p class="bl-av-r" id="avResumo">Seja o primeiro a avaliar.</p></div>
      <div class="bl-est" role="radiogroup" aria-label="Nota de 1 a 5 estrelas">${[1, 2, 3, 4, 5].map(n => `<button type="button" role="radio" aria-checked="false" data-n="${n}" aria-label="${n} ${n > 1 ? 'estrelas' : 'estrela'}">${ESTRELA}</button>`).join('')}</div>
      <p class="bl-av-ok" id="avOk" role="status" aria-live="polite"></p>
    </div>

    <div class="bl-cm" id="comentarios" hidden>
      <h2>Comentários <span id="cmN"></span></h2>
      <ol class="bl-cm-l" id="cmLista"></ol>
      <p class="bl-cm-v" id="cmVazio">Ainda não há comentários. Conte o que você achou do artigo.</p>
      <form class="bl-cm-f" id="cmForm" novalidate>
        <h3>Deixe o seu comentário</h3>
        <div class="bl-cm-g">
          <label><span>Nome</span><input name="nome" autocomplete="name" required maxlength="80"></label>
          <label><span>E-mail <em>(não será publicado)</em></span><input name="email" type="email" autocomplete="email" required maxlength="120"></label>
        </div>
        <label><span>Comentário</span><textarea name="texto" rows="5" required maxlength="2000"></textarea></label>
        <label class="bl-cm-c"><input name="aceite" type="checkbox" required><span>Concordo que o meu nome e o meu comentário sejam publicados nesta página. O e-mail é usado só para contato sobre o comentário.</span></label>
        <div class="bl-cm-a"><button class="btn btn-primary" type="submit">Enviar comentário ${SETA}</button><p id="cmOk" role="status" aria-live="polite"></p></div>
        <p class="bl-cm-m">Os comentários passam por moderação antes de aparecer.</p>
      </form>
    </div>
  </div>
</section>
${rel.length ? `
<!-- S12 · Artigos relacionados (cards de artigo, 10.6) -->
<section class="sec bl-rel" data-surface="light" aria-labelledby="rlT">
  <div class="wrap">
    <div class="bl-rel-c"><h2 class="h2" id="rlT">Continue lendo</h2><a class="link" href="../">Ver todos os artigos ${SETA}</a></div>
    <div class="bl-grade">${rel.map(o => cartao(o, '../')).join('')}</div>
  </div>
</section>
` : ''}
<!-- S14 · CTA final: trocado pelo card do padrão do site (padrao.mjs), com o chamado do tema -->
<section class="cs" id="contato"></section>

</main>`;

  const head = `<!doctype html><html lang="pt-BR" data-tom="neutro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>${esc(a.titulo)} · Blog da Rumo Soluções</title>
<meta name="description" content="${attr(a.resumo)}">
<link rel="canonical" href="${url}">
<meta property="og:type" content="article"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="Rumo Soluções">
<meta property="og:title" content="${attr(a.titulo)}"><meta property="og:description" content="${attr(a.resumo)}"><meta property="og:url" content="${url}">
<meta property="og:image" content="${BASE}assets/blog/${a.slug}/capa-og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="675">
<meta name="twitter:card" content="summary_large_image"><meta property="article:published_time" content="${a.data}">
<script type="application/ld+json">${JSON.stringify(ld)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="../../design-system/tokens.css">
<style>
/* Blog: modelo do artigo (12.6) sobre a base da página Softwares e Aplicativos. Valores em design-system/tokens.css */
`;
  const saida = head + B.css + CSS + '</style></head><body>' + B.corpo + B.menu + '\n\n' + main + '\n\n' + B.rodape + '\n\n' + B.js + JS + '\n})();\n</script>\n</body></html>\n';
  const destino = join(raiz, 'blog', a.slug, 'index.html');
  mkdirSync(dirname(destino), { recursive: true });
  writeFileSync(destino, aplicarPadrao(saida, 'blog', T.cta));
  console.log('ok', destino);
}

// ---------------------------------------------------------------- página do blog (lista de artigos)
// Estrutura da referência do usuário (frameworkdigital.com.br/blog, 2026-12-16), com a identidade da Rumo:
// capa em painel arredondado com o degradê vivo da página Sobre, título em caixa alta à esquerda e frase à direita →
// lista de artigos em uma coluna (imagem grande + cartão branco com tema, data e título) com paginação de 5 em 5 →
// barra lateral fixa: busca, artigos recentes e temas. Sem card final: a página termina na paginação, que aparece sempre,
// mesmo com uma página só. Azul da marca (rumo-500) em tudo o que é azul, por pedido do usuário.
// Páginas 2 em diante em /blog/pagina/N/. Busca e temas filtram no próprio navegador.
const POR_PAGINA = 5;

const dataCurta = d => {
  const [a, m, dd] = d.split('-');
  return `${dd} ${['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'][+m - 1]} ${a}`;
};
const LUPA = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>';
const SETA_P = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>';

// R = caminho da página até /blog/ ('' na página 1, '../../' nas páginas /blog/pagina/N/)
const postHub = (a, R, i) => `<article class="bh-post" data-t="${a.tema}">
        <a class="bh-pi" href="${R}${a.slug}/" tabindex="-1" aria-hidden="true"><img src="${R}../assets/blog/${a.slug}/capa.webp" width="1600" height="900" alt=""${i ? ' loading="lazy"' : ''} decoding="async"></a>
        <div class="bh-ph">
          <div class="bh-pm"><span class="bh-pt">${TEMAS[a.tema].nome}</span><time datetime="${a.data}">${dataCurta(a.data)}</time></div>
          <h2><a href="${R}${a.slug}/">${esc(a.titulo)}</a></h2>
        </div>
      </article>`;

function paginacao(atual, total, R) {
  const href = n => n === 1 ? R || './' : `${R}pagina/${n}/`;
  const nums = [];
  for (let n = 1; n <= total; n++) {
    if (n === 1 || n === total || Math.abs(n - atual) <= 1) nums.push(n);
    else if (nums[nums.length - 1] !== '…') nums.push('…');
  }
  const it = nums.map(n => n === '…' ? '<span class="bh-pg-r">…</span>'
    : n === atual ? `<span class="on" aria-current="page">${n}</span>` : `<a href="${href(n)}">${n}</a>`).join('');
  const VOLTA = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>';
  const ant = atual > 1 ? `<a href="${href(atual - 1)}" aria-label="Página anterior">${VOLTA}</a>` : `<span class="off" aria-hidden="true">${VOLTA}</span>`;
  const prox = atual < total ? `<a href="${href(atual + 1)}" aria-label="Próxima página">${SETA_P}</a>` : `<span class="off" aria-hidden="true">${SETA_P}</span>`;
  return `<nav class="bh-pg" aria-label="Páginas do blog">${ant}${it}${prox}</nav>`;
}

function lateral(todos, R) {
  const temas = [...new Set(todos.map(a => a.tema))];
  return `<aside class="bh-side" aria-label="Navegar pelo blog">
      <div class="bh-w">
        <h2 class="bh-wt">Pesquise aqui</h2>
        <form class="bh-busca" role="search" id="bhBusca"><label class="sr" for="bhQ">Buscar no blog</label><input id="bhQ" type="search" placeholder="Palavra-chave" autocomplete="off"><button type="submit" aria-label="Buscar">${LUPA}</button></form>
      </div>
      <div class="bh-w">
        <h2 class="bh-wt">Artigos recentes</h2>
        <ul class="bh-rec">${todos.slice(0, 3).map(a => `<li><a href="${R}${a.slug}/"><img src="${R}../assets/blog/${a.slug}/capa.webp" width="80" height="80" alt="" loading="lazy" decoding="async"><span><time datetime="${a.data}">${dataCurta(a.data)}</time><b>${esc(a.titulo)}</b></span></a></li>`).join('')}</ul>
      </div>
      <div class="bh-w">
        <h2 class="bh-wt">Temas</h2>
        <ul class="bh-temas">${temas.map(t => `<li><button type="button" data-t="${t}">${TEMAS[t].nome}</button></li>`).join('')}</ul>
      </div>
    </aside>`;
}

// degradê vivo da capa da página Sobre (E86): o gerador copia o script de sobre/index.html, trocando só o seletor do canvas
function capaSobre(raiz) {
  const h = readFileSync(join(raiz, 'sobre', 'index.html'), 'utf8');
  const a = h.indexOf('/* capa: degradê vivo'), b = h.indexOf('/* ISO 9001:', a);
  if (a < 0 || b < 0) throw new Error('script da capa não achado em sobre/index.html');
  const js = h.slice(a, b).trimEnd();
  if (!js.includes("$('.ab-h-cv')")) throw new Error('seletor da capa mudou em sobre/index.html');
  return '\n' + js.replace("$('.ab-h-cv')", "$('.bh-cv')") + '\n';
}

function paginaHub(raiz, todos, atual, total) {
  const R = atual === 1 ? '' : '../../';
  const b = base(raiz);
  // a base vem das páginas de artigo (/blog/<slug>/, dois níveis): reescreve os caminhos para a profundidade desta página
  const um = atual === 1
    ? h => h.replaceAll('href="../">Blog', 'href="./">Blog').replaceAll('"../../', '"../')
    : h => h.replaceAll('href="../">Blog', 'href="../../">Blog').replaceAll('"../../', '"../../../');
  const B = Object.fromEntries(Object.entries(b).map(([k, v]) => [k, um(v)]));
  const lista = todos.slice((atual - 1) * POR_PAGINA, atual * POR_PAGINA);
  const url = BASE + 'blog/' + (atual === 1 ? '' : `pagina/${atual}/`);
  const dados = todos.map(a => ({ s: a.slug, t: a.tema, n: TEMAS[a.tema].nome, ti: a.titulo, r: a.resumo, d: a.data, dc: dataCurta(a.data) }));
  const main = `<main id="top">

<!-- S02 · Capa do blog: painel com o degradê vivo da capa da página Sobre (WebGL, E86), título à esquerda e frase à direita -->
<section class="bh-capa" aria-labelledby="hT">
  <div class="bh-cp">
    <canvas class="bh-cv" aria-hidden="true"></canvas>
    <div class="bh-ci">
      <h1 class="bh-t" id="hT">Blog da Rumo</h1>
      <p class="bh-s">Conteúdos educativos sobre <b>outsourcing, software, IA e infraestrutura</b>, e as novidades da Rumo e do mercado de tecnologia.</p>
    </div>
  </div>
</section>

<!-- S12 · Artigos: lista à esquerda e barra lateral fixa -->
<section class="bh-l" data-surface="light" aria-label="Artigos">
  <div class="bh-g">
    <div class="bh-col">
      <p class="bh-aviso" id="bhAviso" hidden></p>
      <div class="bh-lista" id="bhLista">
      ${lista.map((a, i) => postHub(a, R, i)).join('\n      ')}
      </div>
      ${paginacao(atual, total, R)}
    </div>
    ${lateral(todos, R)}
  </div>
</section>

</main>
<script type="application/json" id="bhDados">${JSON.stringify(dados).replaceAll('<', '\\u003c')}</script>`;
  const ld = { '@context': 'https://schema.org', '@type': 'Blog', name: 'Blog da Rumo Soluções', url, inLanguage: 'pt-BR',
    blogPost: lista.map(a => ({ '@type': 'BlogPosting', headline: a.titulo, url: BASE + 'blog/' + a.slug + '/', datePublished: a.data })) };
  const desc = 'Conteúdos educativos sobre outsourcing de TI, software, inteligência artificial e infraestrutura, e as novidades da Rumo e do mercado de tecnologia.';
  const titulo = atual === 1 ? 'Blog · Rumo Soluções' : `Blog · Página ${atual} · Rumo Soluções`;
  const head = `<!doctype html><html lang="pt-BR" data-tom="neutro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>${titulo}</title>
<meta name="description" content="${desc}">
<link rel="canonical" href="${url}">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="Rumo Soluções">
<meta property="og:title" content="Blog da Rumo Soluções"><meta property="og:description" content="${desc}"><meta property="og:url" content="${url}">
<meta property="og:image" content="${BASE}assets/blog/${todos[0].slug}/capa-og.jpg"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">${JSON.stringify(ld)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="${R}../design-system/tokens.css">
<style>
/* Blog: página com a lista de artigos, sobre a base da página Softwares e Aplicativos. Valores em design-system/tokens.css */
`;
  const saida = head + B.css + CSS + CSS_HUB + '</style></head><body>' + B.corpo + B.menu + '\n\n' + main + '\n\n' + B.rodape + '\n\n' + B.js + JS_HUB + capaSobre(raiz) + '\n})();\n</script>\n</body></html>\n';
  const pasta = atual === 1 ? join(raiz, 'blog') : join(raiz, 'blog', 'pagina', String(atual));
  mkdirSync(pasta, { recursive: true });
  // sem card final (pedido do usuário, 2026-12-16): a página termina na paginação
  writeFileSync(join(pasta, 'index.html'), aplicarPadrao(saida, 'blog'));
  console.log('ok', join(pasta, 'index.html'));
}

export function gerarHub(raiz, todos) {
  const total = Math.max(1, Math.ceil(todos.length / POR_PAGINA));
  rmSync(join(raiz, 'blog', 'pagina'), { recursive: true, force: true });
  for (let n = 1; n <= total; n++) paginaHub(raiz, todos, n, total);
}

const CSS_HUB = `
/* ---------- página do blog (estrutura da referência do usuário) ---------- */
.nav:not(.scrolled){background:var(--color-ink-1000)}
body ::selection{background:var(--color-rumo-500);color:var(--color-ink-0)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
/* capa: painel arredondado com foto, a 16 px das bordas; título na margem do grid do site (a mesma do logo e do rodapé: .wrap, 1440 px com 16 a 80 px de margem),
   frase encostada na margem direita do mesmo grid (pedido do usuário), com as bases na mesma linha. o cálculo do padding desconta os 16 px do painel */
.bh-capa{padding:calc(72px + 16px) 16px 0;background:var(--color-ink-50)}
.bh-cp{position:relative;overflow:hidden;min-height:500px;display:flex;align-items:flex-end;border-radius:var(--radius-2xl);background:var(--color-capa-950);color:var(--color-ink-0)}
.bh-cv{position:absolute;inset:0;width:100%;height:100%;display:block}
.bh-ci{position:relative;z-index:1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));align-items:end;gap:48px;width:100%;padding:0 calc(max((100% + 32px - 1440px) / 2, 0px) + clamp(16px, 5.5vw, 80px) - 16px) 80px}
.bh-t{margin:0;font-size:var(--text-h1);line-height:1;letter-spacing:-0.03em;font-weight:500;text-transform:uppercase;color:var(--color-ink-0)}
.bh-s{justify-self:end;margin:0;max-width:445px;font-size:var(--text-lead);line-height:var(--text-lead--line-height);color:rgba(255,255,255,.78)}
.bh-s b{font-weight:600;color:var(--color-ink-0)}
/* lista + barra lateral */
.bh-l{background:var(--color-ink-50);color:var(--fg);padding:96px 16px 120px}
.bh-g{display:grid;grid-template-columns:minmax(0,1fr) 362px;gap:48px;max-width:1240px;margin:0 auto;align-items:start}
.bh-lista{display:flex;flex-direction:column;gap:60px}
.bh-post{display:flex;flex-direction:column;gap:10px}
.bh-pi{display:block;overflow:hidden;aspect-ratio:14 / 9;border-radius:var(--radius-2xl);background:var(--color-ink-900)}
.bh-pi img{display:block;width:100%;height:100%;object-fit:cover;transition:transform var(--dur-slow) var(--ease-out)}
.bh-post:hover .bh-pi img{transform:scale(1.03)}
.bh-ph{padding:30px;border-radius:var(--radius-2xl);background:var(--color-ink-0)}
.bh-pm{display:flex;align-items:center;gap:16px;margin-bottom:16px;font-size:var(--text-small);line-height:1;text-transform:uppercase}
.bh-pt{font-weight:500;color:var(--color-rumo-500)}
.bh-pm time{color:var(--fg-subtle)}
.bh-ph h2{margin:0;font-size:var(--text-h3);line-height:1.2;letter-spacing:-0.04em;font-weight:400}
.bh-ph h2 a{color:var(--fg);text-decoration:none;transition:color var(--dur-fast) var(--ease-out)}
.bh-post:hover h2 a,.bh-ph h2 a:hover{color:var(--color-rumo-500)}
.bh-aviso{margin:0 0 32px;font-size:var(--text-body);color:var(--fg-muted)}
.bh-aviso button{margin-left:8px;padding:0;border:0;background:none;font:inherit;color:var(--color-rumo-500);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
/* paginação */
.bh-pg{display:flex;justify-content:center;align-items:center;gap:12px;margin-top:64px}
.bh-pg a,.bh-pg span{display:grid;place-items:center;width:50px;height:50px;border-radius:var(--radius-lg);background:var(--color-ink-0);font-size:var(--text-small);font-weight:500;color:var(--fg);text-decoration:none;transition:background-color var(--dur-fast) var(--ease-out),color var(--dur-fast) var(--ease-out)}
.bh-pg a:hover{color:var(--color-rumo-500)}
.bh-pg .on{background:var(--color-rumo-500);color:var(--color-ink-0)}
.bh-pg .bh-pg-r{background:transparent}
.bh-pg .off{color:var(--fg-subtle);opacity:.5}
.bh-pg .ico{width:18px;height:18px}
/* barra lateral */
.bh-side{position:sticky;top:96px;display:flex;flex-direction:column;gap:30px}
.bh-w{padding:30px 30px 34px;border-radius:var(--radius-2xl);background:var(--color-ink-0)}
.bh-wt{margin:0 0 24px;padding-bottom:18px;border-bottom:1px solid var(--border);font-size:1.25rem;line-height:1.2;font-weight:400;letter-spacing:-0.02em;color:var(--color-rumo-500)}
.bh-busca{display:flex;height:50px}
.bh-busca input{flex:1;min-width:0;padding:0 16px;border:0;border-radius:var(--radius-lg) 0 0 var(--radius-lg);background:var(--color-ink-50);font:inherit;font-size:var(--text-small);color:var(--fg)}
.bh-busca input::placeholder{color:var(--fg-subtle)}
.bh-busca input:focus-visible{outline:2px solid var(--color-rumo-500);outline-offset:-2px}
.bh-busca button{display:grid;place-items:center;width:50px;border:0;border-radius:0 var(--radius-lg) var(--radius-lg) 0;background:var(--color-rumo-500);color:var(--color-ink-0);cursor:pointer;transition:background-color var(--dur-fast) var(--ease-out)}
.bh-busca button:hover{background:var(--color-rumo-600)}
.bh-busca .ico{width:18px;height:18px}
.bh-rec{display:flex;flex-direction:column;gap:24px;margin:0;padding:0;list-style:none}
.bh-rec a{display:flex;align-items:center;gap:16px;color:var(--fg);text-decoration:none}
.bh-rec img{flex:none;width:80px;height:80px;object-fit:cover;border-radius:var(--radius-md)}
.bh-rec span{display:flex;flex-direction:column;gap:6px}
.bh-rec time{font-size:var(--text-caption);text-transform:uppercase;color:var(--fg-subtle)}
.bh-rec b{font-size:var(--text-small);line-height:1.4;font-weight:400;transition:color var(--dur-fast) var(--ease-out)}
.bh-rec a:hover b{color:var(--color-rumo-500)}
.bh-temas{display:flex;flex-direction:column;gap:14px;margin:0;padding:0;list-style:none}
.bh-temas button{position:relative;padding:0 0 0 32px;border:0;background:none;font:inherit;font-size:var(--text-small);color:var(--color-rumo-500);cursor:pointer;text-align:left}
.bh-temas button::before{content:"";position:absolute;left:0;top:50%;width:16px;height:16px;margin-top:-8px;border:1px solid var(--border-strong);border-radius:50%;transition:background-color var(--dur-fast) var(--ease-out),border-color var(--dur-fast) var(--ease-out)}
.bh-temas button:hover::before,.bh-temas button.on::before{border-color:var(--color-rumo-500);background:var(--color-rumo-500);box-shadow:inset 0 0 0 3px var(--color-ink-0)}
@media (max-width:1024px){
  .bh-g{grid-template-columns:1fr}
  .bh-side{position:static}
}
@media (max-width:640px){
  .bh-capa{padding:calc(64px + 12px) 12px 0}
  .bh-cp{min-height:420px}
  .bh-ci{grid-template-columns:1fr;gap:16px;padding:0 24px 32px}
  .bh-l{padding:56px 12px var(--section-y)}
  .bh-lista{gap:40px}
  .bh-ph,.bh-w{padding:24px}
}
`;
const JS_HUB = `
/* ---------- página do blog: busca e temas filtram todos os artigos ---------- */
(function(){
  const lista = document.getElementById('bhLista'); if (!lista) return;
  const dados = JSON.parse(document.getElementById('bhDados').textContent);
  const aviso = document.getElementById('bhAviso'), pg = document.querySelector('.bh-pg');
  const original = lista.innerHTML;
  const R = location.pathname.includes('/pagina/') ? '../../' : '';
  const esc = s => s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const norm = s => s.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase();
  const card = a => '<article class="bh-post" data-t="' + a.t + '"><a class="bh-pi" href="' + R + a.s + '/" tabindex="-1" aria-hidden="true"><img src="' + R + '../assets/blog/' + a.s + '/capa.webp" width="1600" height="900" alt="" loading="lazy" decoding="async"></a><div class="bh-ph"><div class="bh-pm"><span class="bh-pt">' + esc(a.n) + '</span><time datetime="' + a.d + '">' + a.dc + '</time></div><h2><a href="' + R + a.s + '/">' + esc(a.ti) + '</a></h2></div></article>';
  const temas = $$('.bh-temas button');
  function mostrar(itens, texto) {
    lista.innerHTML = itens.length ? itens.map(card).join('') : '';
    aviso.innerHTML = esc(texto) + ' <button type="button">Ver todos os artigos</button>';
    aviso.hidden = false; if (pg) pg.hidden = true;
    aviso.querySelector('button').addEventListener('click', limpar);
    lista.closest('.bh-col').scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  function limpar() {
    lista.innerHTML = original; aviso.hidden = true; if (pg) pg.hidden = false;
    temas.forEach(t => t.classList.remove('on')); document.getElementById('bhQ').value = '';
  }
  document.getElementById('bhBusca').addEventListener('submit', e => {
    e.preventDefault();
    const q = norm(document.getElementById('bhQ').value.trim()); if (!q) return limpar();
    const r = dados.filter(a => norm(a.ti + ' ' + a.r + ' ' + a.n).includes(q));
    temas.forEach(t => t.classList.remove('on'));
    mostrar(r, r.length ? r.length + (r.length > 1 ? ' artigos encontrados.' : ' artigo encontrado.') : 'Nenhum artigo encontrado.');
  });
  temas.forEach(b => b.addEventListener('click', () => {
    temas.forEach(t => t.classList.toggle('on', t === b));
    const r = dados.filter(a => a.t === b.dataset.t);
    mostrar(r, 'Artigos sobre ' + b.textContent + ':');
  }));
})();
`;

// ---------------------------------------------------------------- CSS do modelo (só tokens)
export const CSS = `
/* ---------- blog: cabeçalho no preto, corpo no tom neutro (branco ink-0 e cinza ink-50, títulos pretos) ---------- */
body{margin:0}
h1,h2,.h2{font-weight:500;letter-spacing:-0.04em}
h3{font-weight:500}
.bl-prog{position:fixed;left:0;top:0;z-index:200;width:100%;height:2px;background:var(--brand);transform:scaleX(0);transform-origin:0 50%;pointer-events:none}
.bl-meta{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;margin:0;font-family:var(--font-mono);font-size:var(--text-mono-micro);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--fg-muted)}
.bl-meta i{width:3px;height:3px;border-radius:50%;background:var(--fg-subtle)}

/* 01 · cabeçalho: título e resumo de uma margem do grid à outra */
.bl-h{padding:calc(72px + 72px) 0 64px}
.bl-h .wrap{display:flex;flex-direction:column;align-items:flex-start}
.bl-volta{display:inline-flex;align-items:center;gap:8px;margin-bottom:40px;font-size:var(--text-small);color:var(--fg-muted);text-decoration:none;transition:color var(--dur-fast) var(--ease-out)}
.bl-volta:hover{color:var(--fg)}
.bl-volta .ico{width:16px;height:16px}
.bl-t{margin:24px 0 0;width:100%;text-wrap:wrap;font-size:var(--text-h1);line-height:var(--text-h1--line-height);letter-spacing:var(--text-h1--letter-spacing)}
.bl-l{margin:24px 0 0;width:100%;font-size:var(--text-lead);line-height:var(--text-lead--line-height);letter-spacing:var(--text-lead--letter-spacing);color:var(--fg-muted)}
.bl-hb{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px 32px;width:100%;margin-top:40px;padding-top:24px;border-top:1px solid var(--border)}

/* compartilhar: LinkedIn, Stories do Instagram e copiar o link */
.bl-share{display:flex;flex-wrap:wrap;align-items:center;gap:8px}
.bl-rot{margin-right:8px;font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--fg-subtle)}
.bl-bt{display:grid;place-items:center;width:40px;height:40px;padding:0;border:0;border-radius:50%;background:var(--surface-tint);color:var(--fg);cursor:pointer;transition:background var(--dur-fast) var(--ease-out),color var(--dur-fast) var(--ease-out)}
.bl-bt:hover{background:var(--fg);color:var(--bg)}
.bl-bt .ico{width:18px;height:18px}
.bl-ok{flex-basis:100%;font-size:var(--text-caption);color:var(--fg-muted)}
.bl-ok:empty{display:none}

/* 02 · capa: metade no preto, metade no branco */
.bl-ponte{background:linear-gradient(var(--bg) 50%,var(--color-ink-0) 50%)}
.bl-capa{margin:0;aspect-ratio:16 / 9;border-radius:var(--radius-panel);overflow:hidden;background:var(--color-ink-900);box-shadow:0 0 0 1px var(--border-strong)}
.bl-capa img{display:block;width:100%;height:100%;object-fit:cover}

/* 03 · corpo na largura do grid */
.bl-corpo{background:var(--bg);color:var(--fg);padding:var(--section-y-tight) 0 var(--section-y)}
.bl-ind{margin-bottom:56px;border-radius:var(--radius-lg);background:var(--bg-sunken)}
.bl-ind summary{display:flex;align-items:center;gap:16px;padding:20px 28px;cursor:pointer;list-style:none;font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--fg)}
.bl-ind summary::-webkit-details-marker{display:none}
.bl-ind-n{color:var(--fg-subtle)}
.bl-ind summary::after{content:"+";margin-left:auto;font-family:var(--font-sans);font-size:var(--text-h4);line-height:1;transition:transform var(--dur-base) var(--ease-out)}
.bl-ind[open] summary::after{transform:rotate(45deg)}
.bl-ind ol{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px var(--gutter);margin:0;padding:4px 28px 28px;list-style:none;counter-reset:t}
.bl-ind li{counter-increment:t}
.bl-ind a{display:flex;gap:12px;padding:8px 0;font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--fg-muted);text-decoration:none;transition:color var(--dur-fast) var(--ease-out)}
.bl-ind a::before{content:counter(t,decimal-leading-zero);font-family:var(--font-mono);color:var(--brand-text)}
.bl-ind a:hover,.bl-ind a.on{color:var(--fg)}

/* texto do artigo */
.bl-txt{font-size:var(--text-body-article);line-height:var(--text-body-article--line-height);color:var(--fg-muted)}
.bl-txt > :first-child{margin-top:0}
.bl-txt p,.bl-txt ul,.bl-txt ol{margin:0 0 1.25em}
.bl-txt > p:first-child{font-size:var(--text-lead);line-height:var(--text-lead--line-height);color:var(--fg)}
.bl-txt h2{scroll-margin-top:104px;margin:2.2em 0 .7em;font-size:var(--text-h3);line-height:var(--text-h3--line-height);letter-spacing:var(--text-h3--letter-spacing);color:var(--fg)}
.bl-txt strong{font-weight:600;color:var(--fg)}
.bl-txt a{color:var(--brand-text);text-underline-offset:3px}
.bl-txt ul{padding:0;list-style:none}
.bl-txt ul li{position:relative;padding-left:24px;margin-bottom:.5em}
.bl-txt ul li::before{content:"";position:absolute;left:4px;top:.72em;width:6px;height:6px;border-radius:50%;background:var(--brand-text)}
.bl-txt ol{padding-left:1.4em}
.bl-txt ol li{margin-bottom:.5em;padding-left:4px}
.bl-txt blockquote{margin:1.6em 0;padding:4px 0 4px 24px;border-left:2px solid var(--brand-text);color:var(--fg)}
/* tabela */
.bl-tab{margin:2em 0;overflow-x:auto;border-radius:var(--radius-lg);box-shadow:inset 0 0 0 1px var(--border)}
.bl-tab table{width:100%;border-collapse:collapse;font-size:var(--text-body);line-height:var(--text-body--line-height)}
.bl-tab th{padding:16px 24px;text-align:left;font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;font-weight:400;color:var(--fg);background:var(--bg-sunken)}
.bl-tab td{padding:18px 24px;vertical-align:top;border-top:1px solid var(--border);color:var(--fg-muted)}
.bl-tab td:first-child{color:var(--fg)}
.bl-dest{padding:24px 28px;border-radius:var(--radius-lg);background:var(--bg-sunken);box-shadow:inset 2px 0 0 var(--brand-text)}

/* mídia no meio do texto: foto, galeria, vídeo próprio e vídeo do YouTube ou Vimeo */
.bl-fig{margin:2.4em 0}
.bl-fig img,.bl-fig video{display:block;width:100%;height:auto;border-radius:var(--radius-lg);background:var(--bg-sunken)}
.bl-emb{position:relative;aspect-ratio:16 / 9;border-radius:var(--radius-lg);overflow:hidden;background:var(--color-ink-900)}
.bl-emb iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.bl-fig figcaption{margin-top:12px;font-size:var(--text-caption);line-height:var(--text-caption--line-height);color:var(--fg-subtle)}
.bl-galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:var(--gutter);margin:2.4em 0}
.bl-galeria .bl-fig{margin:0}
.bl-galeria .bl-fig img{aspect-ratio:4 / 3;object-fit:cover}

.bl-fontes{margin-top:64px;padding-top:32px;border-top:1px solid var(--border);font-size:var(--text-small);line-height:var(--text-small--line-height)}
.bl-fontes h2{margin:0 0 20px;font-size:var(--text-h4);line-height:var(--text-h4--line-height)}
.bl-fontes li{margin-bottom:12px;overflow-wrap:anywhere}
.bl-share--fim{margin-top:48px;padding-top:32px;border-top:1px solid var(--border)}

/* avaliação de 1 a 5 estrelas */
.bl-av{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:24px 48px;margin-top:64px;padding:40px;border-radius:var(--radius-lg);background:var(--bg-sunken)}
.bl-av[hidden],.bl-cm[hidden]{display:none}
.bl-av h2,.bl-cm h2{margin:0;font-size:var(--text-h3);line-height:var(--text-h3--line-height);letter-spacing:var(--text-h3--letter-spacing)}
.bl-av-r{margin:8px 0 0;font-size:var(--text-small);color:var(--fg-muted)}
.bl-est{display:flex;gap:4px}
.bl-est button{display:grid;place-items:center;width:48px;height:48px;padding:0;border:0;border-radius:50%;background:transparent;color:var(--border-strong);cursor:pointer;transition:color var(--dur-fast) var(--ease-out),transform var(--dur-fast) var(--ease-out)}
.bl-est button:hover{transform:scale(1.08)}
.bl-est svg{width:34px;height:34px;fill:currentColor}
.bl-est button.on{color:var(--brand-text)}
.bl-est[aria-disabled="true"] button{cursor:default;transform:none}
.bl-av-ok{flex-basis:100%;margin:0;font-size:var(--text-small);color:var(--fg-muted)}
.bl-av-ok:empty{display:none}

/* comentários */
.bl-cm{margin-top:80px}
.bl-cm h2 span{color:var(--fg-subtle)}
.bl-cm-l{margin:32px 0 0;padding:0;list-style:none;border-bottom:1px solid var(--border)}
.bl-cm-l:empty{display:none}
.bl-cm-l li{display:grid;grid-template-columns:48px 1fr;gap:4px 16px;padding:28px 0;border-top:1px solid var(--border)}
.bl-cm-av{grid-row:span 2;display:grid;place-items:center;width:48px;height:48px;border-radius:50%;background:var(--surface-tint);font-weight:600;color:var(--fg)}
.bl-cm-q{display:flex;flex-wrap:wrap;gap:4px 12px;align-items:baseline}
.bl-cm-q b{font-weight:600}
.bl-cm-q time{font-size:var(--text-caption);color:var(--fg-subtle)}
.bl-cm-l p{margin:4px 0 0;color:var(--fg-muted);white-space:pre-line}
.bl-cm-v{margin:16px 0 0;color:var(--fg-muted)}
.bl-cm-f{display:flex;flex-direction:column;gap:20px;margin-top:48px;padding:40px;border-radius:var(--radius-lg);background:var(--bg-sunken)}
.bl-cm-f h3{margin:0;font-size:var(--text-h4);line-height:var(--text-h4--line-height)}
.bl-cm-g{display:grid;grid-template-columns:1fr 1fr;gap:20px var(--gutter)}
.bl-cm-f label{display:flex;flex-direction:column;gap:8px;font-size:var(--text-small);font-weight:500}
.bl-cm-f label em{font-style:normal;font-weight:400;color:var(--fg-subtle)}
.bl-cm-f input:not([type="checkbox"]),.bl-cm-f textarea{width:100%;box-sizing:border-box;padding:12px 14px;border:1px solid var(--border);border-radius:var(--radius-md);background:var(--surface);font:inherit;font-size:var(--text-body);color:var(--fg);outline:0;transition:border-color var(--dur-fast) var(--ease-out),box-shadow var(--dur-fast) var(--ease-out)}
.bl-cm-f textarea{resize:vertical;min-height:140px}
.bl-cm-f input:focus,.bl-cm-f textarea:focus{border-color:var(--brand-text);box-shadow:0 0 0 3px var(--surface-tint)}
.bl-cm-f [aria-invalid="true"]{border-color:var(--error)}
.bl-cm-f .bl-cm-c{flex-direction:row;align-items:flex-start;gap:12px;font-weight:400;color:var(--fg-muted)}
.bl-cm-c input{flex:none;width:18px;height:18px;margin:2px 0 0;accent-color:var(--brand-text)}
.bl-cm-a{display:flex;flex-wrap:wrap;align-items:center;gap:16px}
.bl-cm-a p{margin:0;font-size:var(--text-small);color:var(--fg-muted)}
.bl-cm-m{margin:0;font-size:var(--text-caption);color:var(--fg-subtle)}

/* 04 · relacionados */
.bl-rel{background:var(--bg-sunken);color:var(--fg)}
.bl-rel-c{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:16px 32px;margin-bottom:48px}
.bl-rel-c .h2{margin:0}
.bl-rel .link{color:var(--fg)}
.bl-grade{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--gutter)}
.bl-card{display:flex;flex-direction:column;align-items:flex-start;gap:12px;color:var(--fg);text-decoration:none}
.bl-card figure{margin:0 0 8px;width:100%;aspect-ratio:16 / 9;border-radius:var(--radius-lg);overflow:hidden;background:var(--color-ink-900)}
.bl-card img{display:block;width:100%;height:100%;object-fit:cover;transition:transform var(--dur-slow) var(--ease-out)}
.bl-card:hover img{transform:scale(1.03)}
.bl-tema{font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--brand-text)}
.bl-card h3{margin:0;font-size:var(--text-h4);line-height:var(--text-h4--line-height);text-wrap:balance}

/* ---------- responsivo ---------- */
@media (max-width:1100px){
  .nav-links{display:none}
  .foot{grid-template-columns:1fr 1fr 1fr}
  .foot .brand{grid-column:1/-1}
  .bl-ind ol{grid-template-columns:1fr 1fr}
}
@media (max-width:960px){
  .bl-ind ol{grid-template-columns:1fr}
  .bl-grade{grid-template-columns:1fr}
  .bl-cm-g{grid-template-columns:1fr}
}
@media (max-width:640px){
  .nav-right .ai,.nav-right .btn{display:none}
  .menu-btn{display:inline-flex}
  .nav .wrap{gap:16px}
  .bl-h{padding:calc(72px + 32px) 0 40px}
  .bl-volta{margin-bottom:28px}
  .bl-ind summary{padding:16px 20px}
  .bl-ind ol{padding:0 20px 20px}
  .bl-dest,.bl-av,.bl-cm-f{padding:24px}
  .bl-est button{width:44px;height:44px}
  .foot{grid-template-columns:1fr 1fr}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important}
  .js .rv{opacity:1;transform:none}
}
`;

// progresso de leitura, índice, compartilhamento (link e Stories), avaliação e comentários
const JS = `
/* ---------- blog: leitura e compartilhamento ---------- */
(function(){
  const art = $('main[data-artigo]'), txt = $('.bl-txt'); if (!art || !txt) return;
  const slug = art.dataset.artigo, url = art.dataset.url;
  const prog = $('#blProg');
  const mede = () => { const r = txt.getBoundingClientRect(), k = Math.min(1, Math.max(0, (innerHeight * .35 - r.top) / r.height)); prog.style.transform = 'scaleX(' + k + ')'; };
  addEventListener('scroll', mede, { passive: true }); addEventListener('resize', mede); mede();
  // índice: aberto no computador, fechado no celular; acende o tópico em leitura
  const ind = $('.bl-ind'); if (ind && matchMedia('(min-width: 961px)').matches) ind.open = true;
  const links = $$('.bl-ind a'), hs = links.map(a => document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
  if ('IntersectionObserver' in window && hs.length) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; links.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id)); }), { rootMargin: '-15% 0px -75% 0px' });
    hs.forEach(h => io.observe(h));
  }
  const aviso = (b, t) => { const ok = b.closest('.bl-share').querySelector('.bl-ok'); ok.textContent = t; clearTimeout(ok._t); ok._t = setTimeout(() => { ok.textContent = ''; }, 6000); };
  const copia = async () => { try { await navigator.clipboard.writeText(url); return true; } catch { return false; } };
  $$('[data-copiar]').forEach(b => b.addEventListener('click', async () => aviso(b, await copia() ? 'Link copiado.' : url)));

  // Stories do Instagram: monta a imagem 1080 × 1920 (capa, tema e título) e abre o compartilhamento do celular;
  // no computador, baixa a imagem. O link vai copiado para colar no adesivo de link dos Stories.
  const cor = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  const carrega = src => new Promise((ok, erro) => { const i = new Image(); i.onload = () => ok(i); i.onerror = erro; i.src = src; });
  async function story() {
    const W = 1080, H = 1920, M = 96, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
    const c = cv.getContext('2d');
    await Promise.all(['500 80px Inter', '400 36px Inter', '500 30px "Geist Mono"'].map(f => document.fonts.load(f)));
    c.fillStyle = cor('--color-ink-1000') || 'black'; c.fillRect(0, 0, W, H);
    const g = c.createRadialGradient(W / 2, 0, 0, W / 2, 0, 1100); g.addColorStop(0, 'rgba(0,172,229,.28)'); g.addColorStop(1, 'rgba(0,172,229,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    const logo = $('.nav .logo svg');
    if (logo) { const s = logo.outerHTML.replace(/currentColor/g, 'white').replace('<svg', '<svg width="861" height="240"'); const i = await carrega('data:image/svg+xml;charset=utf-8,' + encodeURIComponent(s)); c.drawImage(i, M, 150, 300, 300 * 240 / 861); }
    const capa = await carrega($('.bl-capa img').currentSrc || $('.bl-capa img').src), cw = W - 2 * M, ch = cw * 9 / 16, cy = 320;
    c.save(); c.beginPath(); c.roundRect(M, cy, cw, ch, 32); c.clip(); c.drawImage(capa, M, cy, cw, ch); c.restore();
    let y = cy + ch + 110;
    c.fillStyle = cor('--color-rumo-500') || 'deepskyblue'; c.font = '500 30px "Geist Mono"'; c.fillText(art.dataset.tema.toUpperCase(), M, y);
    c.fillStyle = 'white'; c.font = '500 80px Inter'; y += 110;
    const ps = art.dataset.titulo.split(' '); let l = '', n = 0;
    for (const p of ps) { const t = l ? l + ' ' + p : p; if (c.measureText(t).width > cw && l) { if (n === 6) break; c.fillText(l, M, y); y += 92; n++; l = p; } else l = t; }
    if (l && n < 7) c.fillText(l, M, y);
    c.fillStyle = cor('--color-ink-400') || 'silver'; c.font = '400 36px Inter'; c.fillText('Leia o artigo completo no blog da Rumo Soluções', M, H - 200);
    return new Promise(ok => cv.toBlob(ok, 'image/png'));
  }
  $$('[data-stories]').forEach(b => b.addEventListener('click', async () => {
    b.disabled = true;
    try {
      const blob = await story(), file = new File([blob], 'rumo-' + slug + '-stories.png', { type: 'image/png' });
      const copiado = await copia();
      if (navigator.canShare && navigator.canShare({ files: [file] })) {
        aviso(b, copiado ? 'Link copiado: escolha o Instagram, depois Stories, e cole o link no adesivo de link.' : 'Escolha o Instagram e depois Stories.');
        try { await navigator.share({ files: [file] }); } catch {}
      } else {
        const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = file.name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
        aviso(b, 'Imagem dos Stories baixada' + (copiado ? ' e link copiado' : '') + '. Publique pelo celular e cole o link no adesivo de link.');
      }
    } catch { aviso(b, 'Não foi possível montar a imagem dos Stories.'); }
    b.disabled = false;
  }));
})();

/* ---------- blog: avaliação e comentários ---------- */
(function(){
  const art = $('main[data-artigo]'); if (!art) return;
  const slug = art.dataset.artigo, API = ${JSON.stringify(API)};
  const local = !API.url && /^(localhost|127\\.0\\.0\\.1|\\[::1\\])$/.test(location.hostname);
  if (!API.url && !local) return; // sem o serviço ligado, as seções ficam escondidas no site publicado
  // serviço: Supabase (REST) ou, no teste local, o próprio navegador
  const sb = (p, o = {}) => fetch(API.url + '/rest/v1/' + p, { ...o, headers: { apikey: API.chave, ...(/^sb_publishable_/.test(API.chave) ? {} : { Authorization: 'Bearer ' + API.chave }), 'Content-Type': 'application/json', Prefer: 'return=minimal', ...(o.headers || {}) } })
    .then(r => { if (!r.ok) throw new Error(r.status); return r.status === 204 || r.status === 201 ? null : r.json(); });
  const ls = k => JSON.parse(localStorage.getItem('blog-' + k + '-' + slug) || '[]');
  const lsAdd = (k, v) => localStorage.setItem('blog-' + k + '-' + slug, JSON.stringify([...ls(k), v]));
  const srv = local ? {
    notas: async () => ls('notas'), votar: async n => lsAdd('notas', { nota: n }),
    comentarios: async () => ls('comentarios'), comentar: async d => lsAdd('comentarios', { nome: d.nome, texto: d.texto, criado_em: new Date().toISOString() }),
  } : {
    notas: () => sb('avaliacoes_resumo?artigo=eq.' + slug).then(r => r[0] ? Array.from({ length: r[0].total }, () => ({ nota: r[0].media })) : []),
    votar: n => sb('avaliacoes', { method: 'POST', body: JSON.stringify({ artigo: slug, nota: n }) }),
    comentarios: () => sb('comentarios?select=nome,texto,criado_em&aprovado=eq.true&artigo=eq.' + slug + '&order=criado_em.asc'),
    comentar: d => sb('comentarios', { method: 'POST', body: JSON.stringify({ artigo: slug, nome: d.nome, email: d.email, texto: d.texto }) }),
  };
  const esc = s => String(s).replace(/[&<>"]/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[m]);

  // estrelas
  const av = $('#avaliar'), est = $('.bl-est'), bts = $$('.bl-est button'), res = $('#avResumo'), avOk = $('#avOk');
  const votou = () => localStorage.getItem('blog-votou-' + slug);
  const pinta = n => bts.forEach(b => { b.classList.toggle('on', +b.dataset.n <= n); b.setAttribute('aria-checked', +b.dataset.n === n ? 'true' : 'false'); });
  const resumo = async () => {
    try { const v = await srv.notas(); if (!v.length) { res.textContent = 'Seja o primeiro a avaliar.'; return; }
      const m = v.reduce((s, x) => s + +x.nota, 0) / v.length;
      res.textContent = 'Nota ' + m.toLocaleString('pt-BR', { minimumFractionDigits: 1, maximumFractionDigits: 1 }) + ' de 5 · ' + v.length + (v.length > 1 ? ' avaliações' : ' avaliação');
    } catch { res.textContent = ''; }
  };
  const trava = () => { est.setAttribute('aria-disabled', 'true'); pinta(+votou()); avOk.textContent = 'Obrigado pela sua avaliação.'; };
  bts.forEach(b => {
    b.addEventListener('mouseenter', () => { if (!votou()) pinta(+b.dataset.n); });
    b.addEventListener('click', async () => {
      if (votou()) return;
      try { await srv.votar(+b.dataset.n); localStorage.setItem('blog-votou-' + slug, b.dataset.n); trava(); resumo(); }
      catch { avOk.textContent = 'Não foi possível registrar a nota agora. Tente de novo mais tarde.'; }
    });
  });
  est.addEventListener('mouseleave', () => pinta(+votou() || 0));
  if (votou()) trava();
  av.hidden = false; resumo();

  // comentários (aparecem depois da moderação; no teste local, na hora)
  const cm = $('#comentarios'), lista = $('#cmLista'), vazio = $('#cmVazio'), n = $('#cmN'), f = $('#cmForm'), ok = $('#cmOk');
  const dt = s => new Date(s).toLocaleDateString('pt-BR', { day: 'numeric', month: 'long', year: 'numeric' });
  const iniciais = s => s.trim().split(/\\s+/).filter(Boolean).slice(0, 2).map(p => p[0]).join('').toUpperCase();
  const mostra = async () => {
    try { const v = await srv.comentarios();
      lista.innerHTML = v.map(x => '<li><span class="bl-cm-av" aria-hidden="true">' + esc(iniciais(x.nome)) + '</span><div class="bl-cm-q"><b>' + esc(x.nome) + '</b><time datetime="' + esc(x.criado_em) + '">' + dt(x.criado_em) + '</time></div><p>' + esc(x.texto) + '</p></li>').join('');
      vazio.hidden = v.length > 0; n.textContent = v.length ? '(' + v.length + ')' : '';
    } catch { vazio.hidden = false; }
  };
  f.addEventListener('submit', async e => {
    e.preventDefault();
    const d = Object.fromEntries(new FormData(f)); let erro = false;
    for (const el of f.querySelectorAll('[required]')) { const bad = el.type === 'checkbox' ? !el.checked : !el.value.trim() || (el.type === 'email' && !/^\\S+@\\S+\\.\\S+$/.test(el.value)); el.setAttribute('aria-invalid', bad); erro = erro || bad; }
    if (erro) { ok.textContent = 'Preencha nome, e-mail válido e comentário, e marque a concordância.'; return; }
    const bt = f.querySelector('[type=submit]'); bt.disabled = true;
    try { await srv.comentar({ nome: d.nome.trim(), email: d.email.trim(), texto: d.texto.trim() }); f.reset();
      ok.textContent = local ? 'Comentário publicado (teste local, sem moderação).' : 'Comentário enviado. Ele aparece aqui depois da moderação.'; mostra();
    } catch { ok.textContent = 'Não foi possível enviar agora. Tente de novo mais tarde.'; }
    bt.disabled = false;
  });
  cm.hidden = false; mostra();
})();
`;
