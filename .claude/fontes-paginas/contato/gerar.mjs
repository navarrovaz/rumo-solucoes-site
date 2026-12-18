// Página de contato (2026-12-18, E109): gera contato/index.html.
//   node .claude/fontes-paginas/contato/gerar.mjs <raiz do repositório>
//
// v2, pela segunda referência do usuário (página de contato clara): título grande à esquerda e texto à direita; formulário
// num painel cinza-claro com uma foto do time ao lado; quatro contatos em colunas com ícone em círculo; e um painel final
// de Trabalhe conosco. A página abre no preto do site; o botão "Ver versão clara", ao lado do rótulo, troca para o tom neutro
// claro das páginas de produto (títulos pretos) e fica lembrado no navegador (E109). A v1 (painel escuro com card branco) foi reprovada.
//
// O formulário segue o contrato da API do site no Azure DevOps (repositório site-rumo-wp, pasta api/), sem mudar nada
// no backend: POST /api/contact-submissions com { nome, celular, email, empresa, segmento, mensagem }. Obrigatórios: nome,
// celular (11 dígitos), email e empresa. A API responde 201 quando grava e 400 com os erros de validação.
// No GitHub Pages não há API: o envio falha e a página oferece o WhatsApp e o e-mail comercial.
//
// Menu, rodapé e scripts comuns vêm da página Softwares e Aplicativos, como no blog; os links são reescritos para a
// profundidade de contato/. Foto do card: assets/contato/time-rumo.webp (recorte vertical da foto do profissional com a
// camisa da Rumo enviada pelo usuário em 2026-12-16). Trabalhe conosco: assets/contato/gptw-letreiro.webp (festa do GPTW)
// e assets/sobre/rm-06.webp (Rumo em Movimento), fotos verticais.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { aplicarPadrao } from '../padrao/padrao.mjs';

const raiz = process.argv[2] || '.';
const ORIGEM = '/servicos/softwares-e-aplicativos/';
const WA = 'https://wa.me/5531983256299?text=Ol%C3%A1%2C%20vim%20pelo%20site%20da%20Rumo%20e%20quero%20falar%20com%20o%20time%20comercial';
const EMAIL = 'comercial@rumosolucoes.com';

// ---------------------------------------------------------------- base visual
const sw = readFileSync(join(raiz, 'servicos', 'softwares-e-aplicativos', 'index.html'), 'utf8').replace(/\r\n/g, '\n')
  .replace(/<style data-padrao>[\s\S]*?<\/style>\n?/, '').replace(/<script data-padrao>[\s\S]*?<\/script>\n?/, '');
const trecho = (ini, fim, comFim = false) => {
  const a = sw.indexOf(ini), b = sw.indexOf(fim, a + ini.length);
  if (a < 0 || b < 0) throw new Error('trecho não encontrado: ' + ini);
  return sw.slice(a, comFim ? b + fim.length : b);
};
// links relativos da página de origem (servicos/softwares-e-aplicativos/) reescritos para contato/
const links = h => h.replace(/ aria-current="page"/g, '').replace(/(href|src)="([^"]*)"/g, (m, at, v) => {
  if (!v || /^(?:[a-z]+:|#|\/\/)/i.test(v)) return m;
  const u = new URL(v, 'https://x' + ORIGEM);
  return `${at}="..${u.pathname}${u.search}${u.hash}"`;
});
const B = {
  css: trecho(':root{color-scheme:dark}', '/* ---------- S02 · hero') + '\n' + trecho('/* ---------- rodapé', '/* ---------- responsivo'),
  corpo: trecho('</style></head><body>', '<header class="nav"').replace('</style></head><body>', ''),
  menu: links(trecho('<header class="nav"', '<main id="top">').trimEnd()),
  rodape: links(trecho('<footer>', '</footer>', true)),
  js: trecho('<script src="https://cdn.jsdelivr.net/npm/lenis', '/* ---------- hero: a luz de cima'),
};
// ícones das redes e do WhatsApp: os mesmos do rodapé
const redes = (B.rodape.match(/<ul class="redes"[\s\S]*?<\/ul>/) || [])[0];
const waSvg = (B.rodape.match(/<a class="wpp"[^>]*>\s*(<svg[\s\S]*?<\/svg>)/) || [])[1];
if (!redes || !waSvg) throw new Error('redes sociais ou ícone do WhatsApp não achados no rodapé');

// ---------------------------------------------------------------- ícones (traço de 1,8, biblioteca da 6.1)
const svg = (d, cls = '') => `<svg${cls ? ` class="${cls}"` : ''} viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
const I = {
  mail: svg('<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>'),
  pin: svg('<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>'),
  rede: svg('<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.59 13.51 6.83 3.98"/><path d="m15.41 6.51-6.82 3.98"/>'),
  alerta: svg('<circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/>'),
  baixo: svg('<path d="m6 9 6 6 6-6"/>', 'ct-sel-i'),
  sol: svg('<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>', 'ct-tom-sol'),
  lua: svg('<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>', 'ct-tom-lua'),
  diag: svg('<path d="M7 17 17 7"/><path d="M7 7h10v10"/>'),
  seta: '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>',
};
const wa = waSvg.replace('<svg', '<svg class="ct-wa"');

// ---------------------------------------------------------------- formulário
const SEGMENTOS = ['Saúde', 'Saneamento', 'Bancos e seguradoras', 'Serviços financeiros', 'Automotivo e locação de veículos',
  'Recursos humanos', 'Setor público', 'Indústria', 'Varejo', 'Tecnologia', 'Outro'];
const erro = id => `<p class="ct-e" id="${id}E" hidden>${I.alerta}<span></span></p>`;
const campo = ({ id, nome, rotulo, tipo = 'text', extra = '' }) =>
  `<div class="ct-c"><label for="${id}">${rotulo}</label>`
  + `<input id="${id}" name="${nome}" type="${tipo}" ${extra} required aria-describedby="${id}E">${erro(id)}</div>`;

const form = `<form class="ct-f rv" id="ctForm" novalidate aria-label="Formulário de contato">
        <div class="ct-gr">
          ${campo({ id: 'ctNome', nome: 'nome', rotulo: 'Nome', extra: 'autocomplete="name" maxlength="120" placeholder="Seu nome completo"' })}
          ${campo({ id: 'ctEmail', nome: 'email', rotulo: 'E-mail', tipo: 'email', extra: 'autocomplete="email" maxlength="254" placeholder="voce@empresa.com.br"' })}
          ${campo({ id: 'ctCel', nome: 'celular', rotulo: 'Celular', tipo: 'tel', extra: 'autocomplete="tel-national" inputmode="numeric" maxlength="15" placeholder="(31) 99999-9999"' })}
          ${campo({ id: 'ctEmpresa', nome: 'empresa', rotulo: 'Empresa', extra: 'autocomplete="organization" maxlength="160" placeholder="Nome da empresa"' })}
          <div class="ct-c w"><label for="ctSeg">Segmento da empresa <small>(opcional)</small></label><span class="ct-sel"><select id="ctSeg" name="segmento"><option value="">Selecione o segmento</option>${SEGMENTOS.map(s => `<option>${s}</option>`).join('')}</select>${I.baixo}</span></div>
          <div class="ct-c w"><label for="ctMsg">Mensagem <small>(opcional)</small></label><textarea id="ctMsg" name="mensagem" rows="4" maxlength="2000" placeholder="Conte em poucas linhas o que você precisa"></textarea></div>
        </div>
        <div class="ct-acoes">
          <button class="ct-env" id="ctEnv" type="submit"><span class="ct-env-t">Enviar mensagem</span><span class="ct-env-i">${I.diag}</span></button>
          <p class="ct-pv">Usamos os seus dados só para responder a este contato.<br>Saiba mais na <a href="../sobre/politica-de-privacidade/">Política de Privacidade</a>.</p>
        </div>
        <p class="ct-st" id="ctSt" role="status" aria-live="polite" hidden></p>
      </form>`;

const contato = (icone, titulo, corpo) => `<li class="rv"><span class="ct-ic">${icone}</span><h2 class="ct-k">${titulo}</h2>${corpo}</li>`;

const main = `<main id="top">
<script>if(document.documentElement.hasAttribute('data-claro'))document.currentScript.parentElement.setAttribute('data-surface','light')</script>

<!-- S02 · Contato (E109): título grande à esquerda e texto à direita -->
<section class="ct-h" aria-labelledby="ctT">
  <div class="wrap g12">
    <div class="ct-h-t">
      <div class="ct-h-top rv"><span class="micro-l">Contato</span><button class="ct-tom" id="ctTom" type="button" aria-pressed="false">${I.sol}${I.lua}<span>Ver versão clara</span></button></div>
      <h1 class="ct-t rv" id="ctT">Fale com a <span class="ac">Rumo</span></h1>
    </div>
    <p class="ct-h-l rv">Conte o que a sua empresa precisa em profissionais de TI, softwares, aplicativos, IA ou infraestrutura. Um especialista da Rumo retorna o contato.</p>
  </div>
</section>

<div class="wrap" aria-hidden="true"><hr class="ct-hr"></div>

<!-- S11 · Formulário (E109): painel cinza-claro com o formulário e a foto do time ao lado -->
<section class="ct-fs" aria-label="Formulário de contato">
  <div class="wrap g12">
    ${form}
    <figure class="ct-foto rv"><img src="../assets/contato/time-rumo.webp" width="728" height="1072" alt="Profissional da Rumo, de camisa preta com o logo da empresa, sentado diante do computador no escritório" loading="eager" decoding="async"><figcaption>Time Rumo</figcaption></figure>
  </div>
</section>

<div class="wrap" aria-hidden="true"><hr class="ct-hr"></div>

<!-- S10 · Canais de contato (E109): quatro colunas com ícone em círculo -->
<section class="ct-cn" aria-label="Canais de contato">
  <div class="wrap">
    <ul class="ct-cols">
      ${contato(wa, 'WhatsApp comercial', `<a class="ct-v" href="${WA}" target="_blank" rel="noopener">+55 31 98325-6299</a>`)}
      ${contato(I.mail, 'Escreva para nós', `<a class="ct-v" href="mailto:${EMAIL}">${EMAIL}</a>`)}
      ${contato(I.pin, 'Onde estamos', '<p class="ct-v">Av. Prefeito João Daher, 1045<br>Lundcéia, Lagoa Santa, MG</p>')}
      ${contato(I.rede, 'Redes sociais', redes.replace('class="redes"', 'class="redes ct-rs"'))}
    </ul>
  </div>
</section>

<div class="wrap" aria-hidden="true"><hr class="ct-hr"></div>

<!-- S14 · Trabalhe conosco (E109): painel final para quem quer fazer parte do time, com fotos verticais da cultura -->
<section class="ct-fim" aria-labelledby="fimT">
  <div class="wrap">
    <div class="ct-fim-p">
      <div class="ct-fim-tx">
        <span class="micro-l rv">Trabalhe conosco</span>
        <h2 class="ct-fim-t rv" id="fimT">Construa a sua carreira <span class="ac">na Rumo.</span></h2>
        <p class="ct-fim-l rv">Plano de carreira, feedback constante, treinamentos internos, mais de 20 benefícios e um RH sempre presente, numa empresa certificada Great Place to Work.</p>
        <div class="ct-fim-b rv">
          <a class="btn btn-primary lg" href="https://jobs.compleo.app/rumosolucoes/joblist" target="_blank" rel="noopener">Ver vagas abertas ${I.seta}</a>
          <a class="btn btn-secondary lg" href="../sobre/">Conhecer a nossa cultura</a>
        </div>
      </div>
      <div class="ct-fim-f">
        <img class="rv" src="../assets/contato/gptw-letreiro.webp" width="900" height="1200" alt="Colaboradoras da Rumo na festa da certificação Great Place to Work, atrás das letras iluminadas GPTW" loading="lazy" decoding="async">
        <img class="rv" src="../assets/sobre/rm-06.webp" width="760" height="1040" alt="Colaborador da Rumo sorrindo durante uma corrida do Rumo em Movimento" loading="lazy" decoding="async">
      </div>
    </div>
  </div>
</section>

</main>`;

const CSS = `
/* ---------- Contato (E109): abre no preto do site; o botão ao lado do rótulo troca para o claro no tom neutro ([data-claro]) ---------- */
main{background:var(--bg);color:var(--fg)}
/* versão clara: fundo branco e menu escuro sobre o branco */
[data-claro] body{background:var(--color-ink-0)}
[data-claro] footer{background:var(--color-ink-1000)}
[data-claro] .nav{background:rgba(255,255,255,.82);backdrop-filter:blur(14px) saturate(140%);-webkit-backdrop-filter:blur(14px) saturate(140%)}
[data-claro] .nav.scrolled{background:rgba(255,255,255,.88);border-bottom-color:var(--color-ink-200)}
[data-claro] .nav .logo path{fill:var(--color-ink-1000)}
[data-claro] :is(.nav-links,.nav-right .ai,.menu-btn){color:var(--color-ink-600)}
[data-claro] .menu-btn .ico{stroke:var(--color-ink-1000)}
[data-claro] :is(.nav-links a:hover,.nav-right .ai:hover,.nav-dd-btn:hover,.nav-dd-btn[aria-expanded="true"]){color:var(--color-ink-1000)}
/* no claro, títulos 100% pretos, sem o trecho em azul (E73) */
[data-claro] :is(h1,h2) .ac{color:var(--fg);-webkit-text-fill-color:var(--fg)}
/* botão de troca de versão, discreto, ao lado do rótulo */
.ct-h-top{display:flex;align-items:center;flex-wrap:wrap;gap:12px 20px}
.ct-tom{display:inline-flex;align-items:center;gap:8px;height:32px;padding:0 12px;border:0;border-radius:var(--radius-pill);background:none;box-shadow:inset 0 0 0 1px var(--border);color:var(--fg-muted);font:inherit;font-size:var(--text-caption);cursor:pointer;transition:color var(--dur-fast) var(--ease-out),box-shadow var(--dur-fast) var(--ease-out)}
.ct-tom:hover{color:var(--fg);box-shadow:inset 0 0 0 1px var(--border-strong)}
.ct-tom:focus-visible{outline:2px solid var(--focus-ring);outline-offset:2px}
.ct-tom svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.ct-tom .ct-tom-lua,[data-claro] .ct-tom .ct-tom-sol{display:none}
[data-claro] .ct-tom .ct-tom-lua{display:block}

/* S02 · título grande e texto à direita */
/* linha cinza entre as seções (pedido do usuário, E109) */
.ct-hr{display:block;height:1px;margin:0;border:0;background:var(--border)}
.ct-h{padding:calc(72px + clamp(48px,7vw,104px)) 0 clamp(48px,5vw,72px)}
.ct-h .g12{align-items:end;row-gap:24px}
.ct-h-t{grid-column:1/8}
.ct-t{margin:20px 0 0;font-size:var(--text-display);line-height:var(--text-display--line-height);letter-spacing:var(--text-display--letter-spacing);font-weight:var(--text-display--font-weight);color:var(--fg)}
.ct-h-l{grid-column:8/13;justify-self:end;max-width:540px;margin:0;text-wrap:balance;font-size:var(--text-body);line-height:var(--text-body--line-height);color:var(--fg-muted);text-align:right}

/* S11 · formulário e foto */
.ct-fs{padding:clamp(48px,5vw,72px) 0 clamp(64px,7vw,104px)}
.ct-fs .g12{row-gap:16px}
.ct-f{grid-column:1/9;min-width:0;padding:clamp(24px,3vw,40px);border-radius:var(--radius-2xl);background:var(--bg-sunken)}
.ct-gr{display:grid;grid-template-columns:1fr 1fr;gap:20px 16px}
.ct-c{display:flex;flex-direction:column;gap:8px;min-width:0}
.ct-c.w{grid-column:1/-1}
.ct-c label{font-size:var(--text-small);font-weight:500;color:var(--fg)}
.ct-c label small{font-size:var(--text-small);font-weight:400;color:var(--fg-subtle)}
.ct-c input,.ct-c select,.ct-c textarea{width:100%;height:48px;padding:0 14px;border-radius:var(--radius-md);border:1px solid transparent;background:var(--surface-tint);color:var(--fg);font-family:var(--font-sans);font-size:var(--text-body);transition:border-color var(--dur-fast) var(--ease-out),box-shadow var(--dur-fast) var(--ease-out),background-color var(--dur-fast) var(--ease-out)}
.ct-c textarea{height:auto;min-height:120px;padding:12px 14px;resize:vertical;line-height:var(--text-body--line-height)}
.ct-c input::placeholder,.ct-c textarea::placeholder{color:var(--fg-subtle);opacity:1}
.ct-c input:hover,.ct-c select:hover,.ct-c textarea:hover{border-color:var(--border-strong)}
.ct-c input:focus-visible,.ct-c select:focus-visible,.ct-c textarea:focus-visible{outline:none;background:var(--color-ink-0);border-color:var(--color-rumo-700);box-shadow:0 0 0 3px rgba(0,172,229,.16)}
.ct-sel{position:relative;display:block}
.ct-sel select{appearance:none;-webkit-appearance:none;padding-right:44px;cursor:pointer}
.ct-sel select:invalid,.ct-sel select:has(option[value=""]:checked){color:var(--fg-subtle)}
.ct-sel .ct-sel-i{position:absolute;right:14px;top:50%;width:18px;height:18px;margin-top:-9px;pointer-events:none;fill:none;stroke:var(--fg-subtle);stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.ct-c.erro input{border-color:var(--error);background:var(--color-ink-0)}
.ct-e{display:flex;align-items:center;gap:6px;margin:0;font-size:var(--text-caption);line-height:var(--text-caption--line-height);color:var(--error)}
.ct-e[hidden]{display:none}
.ct-e svg{flex:none;width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.ct-acoes{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px 24px;margin-top:28px}
/* botão em pílula com o círculo da seta ao lado, como na referência, no azul da marca */
.ct-env{display:inline-flex;align-items:center;gap:4px;padding:0;border:0;background:none;cursor:pointer;font:inherit}
.ct-env-t{display:inline-flex;align-items:center;height:52px;padding:0 26px;border-radius:var(--radius-pill);background:var(--brand);color:var(--on-brand);font-size:var(--text-button);font-weight:500;white-space:nowrap;transition:background-color var(--dur-fast) var(--ease-out)}
.ct-env-i{display:grid;place-items:center;width:52px;height:52px;border-radius:var(--radius-pill);background:var(--brand);color:var(--on-brand);transition:background-color var(--dur-fast) var(--ease-out),transform var(--dur-base) var(--ease-out)}
.ct-env-i svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.ct-env:hover .ct-env-t,.ct-env:hover .ct-env-i{background:var(--brand-hover)}
.ct-env:hover .ct-env-i{transform:rotate(45deg)}
.ct-env:active .ct-env-t,.ct-env:active .ct-env-i{background:var(--brand-pressed)}
.ct-env:disabled{cursor:progress}
.ct-env:disabled .ct-env-t,.ct-env:disabled .ct-env-i{background:var(--color-ink-200);color:var(--color-ink-550)}
.ct-pv{margin:0;font-size:var(--text-caption);line-height:var(--text-caption--line-height);color:var(--fg-subtle);text-align:right}
.ct-pv a{color:var(--fg-muted);text-decoration:underline;text-underline-offset:3px}
.ct-pv a:hover{color:var(--brand-text)}
.ct-st{display:flex;align-items:flex-start;gap:10px;margin:20px 0 0;font-size:var(--text-small);line-height:var(--text-small--line-height);color:var(--fg-muted)}
.ct-st[hidden]{display:none}
.ct-st[data-tom="ok"]{color:var(--fg)}
.ct-st[data-tom="ok"]::before{content:"";flex:none;width:6px;height:6px;margin-top:8px;border-radius:50%;background:var(--success)}
.ct-st[data-tom="erro"]{color:var(--error)}
.ct-st a{color:inherit;text-decoration:underline;text-underline-offset:3px}
.ct-foto{grid-column:9/13;position:relative;margin:0;min-height:100%;border-radius:var(--radius-2xl);overflow:hidden;background:var(--surface-tint)}
.ct-foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.ct-foto figcaption{position:absolute;top:20px;right:20px;display:inline-flex;align-items:center;height:32px;padding:0 14px;border-radius:var(--radius-pill);border:1px solid rgba(255,255,255,.7);color:var(--color-ink-0);font-size:var(--text-caption);background:rgba(0,0,0,.18);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}

/* S10 · canais em quatro colunas */
.ct-cn{padding:clamp(64px,7vw,104px) 0}
.ct-cols{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:40px 24px;margin:0;padding:0;list-style:none;text-align:center}
.ct-cols li{display:flex;flex-direction:column;align-items:center;min-width:0}
.ct-ic{display:grid;place-items:center;width:56px;height:56px;border-radius:var(--radius-pill);background:var(--color-ink-0);box-shadow:var(--shadow-md);color:var(--fg)}
.ct-ic svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.ct-ic svg.ct-wa{fill:currentColor;stroke:none}
.ct-k{margin:24px 0 0;font-size:var(--text-h4);line-height:var(--text-h4--line-height);letter-spacing:var(--text-h4--letter-spacing);font-weight:500;color:var(--fg)}
.ct-v{display:block;margin:10px 0 0;font-size:var(--text-body);line-height:var(--text-body--line-height);color:var(--fg-muted);transition:color var(--dur-fast) var(--ease-out);overflow-wrap:anywhere}
a.ct-v:hover{color:var(--brand-text)}
.ct-rs{display:flex;justify-content:center;flex-wrap:wrap;gap:10px;margin:12px 0 0;padding:0;list-style:none}
.ct-rs a{display:grid;place-items:center;width:40px;height:40px;border-radius:var(--radius-pill);border:1px solid var(--border);color:var(--fg-muted);transition:color .2s,background-color .2s,border-color .2s}
.ct-rs a:hover,.ct-rs a:focus-visible{color:var(--color-ink-0);background:var(--color-rumo-500);border-color:var(--color-rumo-500)}
.ct-rs svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}

/* S14 · painel final com fotos */
.ct-fim{padding:clamp(64px,7vw,104px) 0 var(--section-y)}
.ct-fim-p{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(32px,5vw,72px);align-items:center;padding:clamp(28px,5vw,64px);border-radius:var(--radius-2xl);background:var(--bg-sunken)}
.ct-fim-t{margin:20px 0 0;font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing);font-weight:var(--text-h2--font-weight);color:var(--fg);max-width:16ch}
.ct-fim-l{margin:20px 0 32px;max-width:460px;font-size:var(--text-body);line-height:var(--text-body--line-height);color:var(--fg-muted);max-width:440px}
.ct-fim-b{display:flex;flex-wrap:wrap;gap:12px}
[data-claro] .ct-fim .btn-secondary{color:var(--fg);box-shadow:inset 0 0 0 1px var(--border-strong)}
[data-claro] .ct-fim .btn-secondary:hover{background:var(--surface-tint);box-shadow:inset 0 0 0 1px var(--fg-subtle)}
.ct-fim-f{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ct-fim-f img{width:100%;height:auto;aspect-ratio:3/4;object-fit:cover;border-radius:var(--radius-xl)}
.ct-fim-f img:first-child{object-position:50% 40%}
.ct-fim-f img:last-child{object-position:50% 30%}

/* ---------- responsivo ---------- */
@media (max-width:1100px){
  .nav-links{display:none}
  .foot{grid-template-columns:1fr 1fr 1fr}
  .foot .brand{grid-column:1/-1}
  .ct-cols{grid-template-columns:1fr 1fr}
}
@media (max-width:960px){
  .ct-h-t,.ct-h-l,.ct-f,.ct-foto{grid-column:1/-1}
  .ct-h-l{text-align:left;max-width:560px}
  .ct-foto{min-height:0;aspect-ratio:3/4;width:100%;max-width:520px}
  .ct-fim-p{grid-template-columns:1fr}
}
@media (max-width:640px){
  .nav-right .ai,.nav-right .btn{display:none}
  .menu-btn{display:inline-flex}
  .nav .wrap{gap:16px}
  .foot{grid-template-columns:1fr 1fr}
  .ct-gr{grid-template-columns:1fr}
  .ct-cols{grid-template-columns:1fr}
  .ct-f{padding:24px 20px}
  .ct-acoes{flex-direction:column;align-items:flex-start}
  .ct-pv{text-align:left}
  .ct-foto{aspect-ratio:4/5}
  .ct-fim-p{padding:28px 20px}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important}
  .js .rv{opacity:1;transform:none}
}
`;

const JS = `
/* ---------- contato: troca entre a versão no preto e a clara (lembrada no navegador) ---------- */
(() => {
  const bt = $('#ctTom'); if (!bt) return;
  const html = document.documentElement, main = $('main');
  const aplicar = claro => {
    html.toggleAttribute('data-claro', claro);
    if (claro) { html.setAttribute('data-tom', 'neutro'); main.setAttribute('data-surface', 'light'); }
    else { html.removeAttribute('data-tom'); main.removeAttribute('data-surface'); }
    bt.setAttribute('aria-pressed', String(claro));
    bt.querySelector('span').textContent = claro ? 'Ver versão escura' : 'Ver versão clara';
  };
  aplicar(html.hasAttribute('data-claro'));
  bt.addEventListener('click', () => {
    const claro = !html.hasAttribute('data-claro');
    aplicar(claro);
    try { localStorage.setItem('rumo-contato-tom', claro ? 'claro' : 'escuro'); } catch (e) {}
  });
})();

/* ---------- contato: envio pela API do site (POST /api/contact-submissions, mesmo contrato do formulário anterior) ---------- */
(() => {
  const f = $('#ctForm'); if (!f) return;
  const st = $('#ctSt'), bt = $('#ctEnv'), tel = f.elements.celular;
  const dig = v => v.replace(/\\D/g, '');
  const mascara = v => { const d = dig(v).slice(0, 11); if (!d) return ''; if (d.length <= 2) return '(' + d; if (d.length <= 7) return '(' + d.slice(0, 2) + ') ' + d.slice(2); return '(' + d.slice(0, 2) + ') ' + d.slice(2, 7) + '-' + d.slice(7); };
  const regras = {
    nome: v => v.trim() ? '' : 'Informe o seu nome.',
    email: v => !v.trim() ? 'Informe o seu e-mail.' : /^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(v.trim()) ? '' : 'Confira o e-mail. Ex.: voce@empresa.com.br',
    celular: v => !dig(v) ? 'Informe o seu celular com DDD.' : dig(v).length === 11 ? '' : 'Informe o celular com DDD e 9 dígitos. Ex.: (31) 99999-9999',
    empresa: v => v.trim() ? '' : 'Informe o nome da empresa.',
  };
  const marcar = (n, msg) => {
    const el = f.elements[n], c = el.closest('.ct-c'), e = c.querySelector('.ct-e');
    c.classList.toggle('erro', !!msg); el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    e.querySelector('span').textContent = msg; e.hidden = !msg;
  };
  const validar = n => { const msg = regras[n](f.elements[n].value); marcar(n, msg); return !msg; };
  tel.addEventListener('input', () => { tel.value = mascara(tel.value); });
  Object.keys(regras).forEach(n => {
    const el = f.elements[n];
    el.addEventListener('blur', () => { if (el.value) validar(n); });
    el.addEventListener('input', () => { if (el.closest('.erro')) validar(n); });
  });
  const status = (tom, html) => { st.dataset.tom = tom; st.innerHTML = html; st.hidden = !html; };
  f.addEventListener('submit', async ev => {
    ev.preventDefault();
    const ruins = Object.keys(regras).filter(n => !validar(n));
    if (ruins.length) { status('erro', 'Confira os campos marcados.'); f.elements[ruins[0]].focus(); return; }
    const d = new FormData(f), corpo = {};
    ['nome', 'celular', 'email', 'empresa', 'segmento', 'mensagem'].forEach(k => { corpo[k] = String(d.get(k) || '').trim(); });
    bt.disabled = true; status('', 'Enviando...');
    try {
      const r = await fetch('/api/contact-submissions', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corpo) });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      f.reset();
      status('ok', 'Mensagem enviada. Um especialista da Rumo vai falar com você em breve.');
    } catch (e) {
      status('erro', (e.message === 'HTTP 429' ? 'Você já enviou algumas mensagens agora há pouco. Tente de novo em alguns minutos' : 'Não foi possível enviar agora. Tente de novo em instantes') + ' ou fale com a gente pelo <a href="${WA}" target="_blank" rel="noopener">WhatsApp</a> ou pelo e-mail <a href="mailto:${EMAIL}">${EMAIL}</a>.');
    } finally { bt.disabled = false; }
  });
})();
`;

const head = `<!doctype html><html lang="pt-BR" data-tom="neutro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Contato | Rumo Soluções</title>
<meta name="description" content="Fale com a Rumo Soluções: formulário, e-mail e WhatsApp comercial para terceirização de profissionais de TI, softwares, aplicativos, agentes de IA e suporte de infraestrutura.">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="Rumo Soluções">
<meta property="og:title" content="Contato | Rumo Soluções"><meta property="og:description" content="Fale com a Rumo: formulário, e-mail e WhatsApp comercial.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="../design-system/tokens.css">
<style>
/* Contato (E109) sobre a base da página Softwares e Aplicativos. Valores em design-system/tokens.css */
`;

// ---------------------------------------------------------------- versão no preto (padrão ao abrir)
// Painéis no degradê ink-925 → ink-950 sem contorno (containers no preto), campos em surface, títulos em degradê com o
// trecho em azul (E72). Valem só enquanto a página não está no claro.
const ESCURO = `
/* ---------- versão no preto (padrão ao abrir) ---------- */
:root:not([data-claro]) footer{background:var(--bg)}
:root:not([data-claro]) :is(.ct-f,.ct-fim-p){background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950))}
:root:not([data-claro]) :is(.ct-c input,.ct-c select,.ct-c textarea){background:var(--surface)}
:root:not([data-claro]) :is(.ct-c input:focus-visible,.ct-c select:focus-visible,.ct-c textarea:focus-visible){background:var(--surface);border-color:var(--focus-ring);box-shadow:0 0 0 3px rgba(0,172,229,.24)}
:root:not([data-claro]) .ct-c.erro input{background:var(--surface)}
:root:not([data-claro]) :is(.ct-env:disabled .ct-env-t,.ct-env:disabled .ct-env-i){background:var(--surface-raised);color:var(--fg-subtle)}
:root:not([data-claro]) .ct-ic{background:var(--surface);box-shadow:inset 0 0 0 1px var(--border)}
:root:not([data-claro]) .ct-foto{background:var(--surface)}
`;
// a escolha fica no navegador; o script no head aplica o claro antes de pintar a página
const TOM = "<script>try{if(localStorage.getItem('rumo-contato-tom')==='claro'){document.documentElement.setAttribute('data-claro','');document.documentElement.setAttribute('data-tom','neutro')}}catch(e){}</script>\n";
const pagHead = head.replace(' data-tom="neutro"', '').replace('<link rel="preconnect"', TOM + '<link rel="preconnect"');
const saida = pagHead + B.css + CSS + ESCURO + '</style></head><body>' + B.corpo + B.menu + '\n\n' + main + '\n\n' + B.rodape + '\n\n' + B.js + JS + '\n})();\n</script>\n</body></html>\n';
mkdirSync(join(raiz, 'contato'), { recursive: true });
const arq = join(raiz, 'contato', 'index.html');
writeFileSync(arq, aplicarPadrao(saida, 'contato'));
console.log('ok', arq);
