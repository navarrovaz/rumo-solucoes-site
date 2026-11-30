# Monta scratchpad/ia/modelo.html (v2): hero na linha do aigentx e blocagem na linha do taskxen,
# com os blocos comuns do modelo da Terceirização.   python montar.py
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
T = io.open(os.path.join(aqui, '..', 'terceirizacao', 'modelo.html'), encoding='utf-8').read()

def entre(a, b, s=T):
    i = s.index(a); j = s.index(b, i)
    return s[i:j]

def svg(d, cls='ico'):
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, d)

SETA = svg('<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>')
CHK = '<path d="M20 6 9 17l-5-5"/>'
I = {
 'bot': '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 8V4"/><path d="M9 14h.01"/><path d="M15 14h.01"/>',
 'code': '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
 'sliders': '<path d="M4 21v-7"/><path d="M4 10V3"/><path d="M12 21v-9"/><path d="M12 8V3"/><path d="M20 21v-5"/><path d="M20 12V3"/><path d="M1 14h6"/><path d="M9 8h6"/><path d="M17 16h6"/>',
 'shield': '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'layers': '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
 'pulse': '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
 'mic': '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0"/><path d="M12 18v3"/>',
 'video': '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10 5-3v10l-5-3z"/>',
 'image': '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/>',
 'file': '<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4"/>',
 'chat': '<path d="M21 12a8 8 0 0 1-11.5 7.2L4 21l1.8-5.2A8 8 0 1 1 21 12z"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
 'refresh': '<path d="M21 12a9 9 0 0 1-15.5 6.2"/><path d="M3 12A9 9 0 0 1 18.5 5.8"/><path d="M18 2v4h-4"/><path d="M6 22v-4h4"/>',
 'chart': '<path d="M3 3v18h18"/><path d="M8 16v-5"/><path d="M13 16V8"/><path d="M18 16v-9"/>',
}

# ------------------------------------------------------------------ cabeça e CSS reaproveitado
head = r'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Inteligência Artificial · Rumo Soluções</title>
<meta name="description" content="Agentes de IA construídos sob medida e integrados ao ERP, ao CRM e aos sistemas que a sua empresa já usa. Rumo AI, o braço de inteligência artificial da Rumo.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="../../design-system/tokens.css">
<style>
/* Inteligência Artificial (Rumo AI): hero de referência aigentx e blocagem de referência taskxen, no escuro da Rumo, grid de 12 colunas do .wrap (1440px), acento ciano (2.5). Valores em design-system/tokens.css · design system v0.8.3 */
:root{color-scheme:dark}
/*CSS_BASE*/

'''
comum = entre('/* ---------- estrutura comum ---------- */', '/* hero: o mesmo contorno neon')
pill = entre('.pill{display:inline-flex', '.th h1 .ln')
marquee = entre('.marquee{position:relative', '/* modelos de contratação')
etapas_faq_form = entre('/* ---------- S05 · como funciona: quatro etapas', '/* ---------- responsivo ---------- */')

css = r'''/* contorno neon que segue o cursor (M20) */
.lum::before,.lum::after{content:"";position:absolute;inset:0;z-index:3;border-radius:inherit;padding:1px;pointer-events:none;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.lum::before{background:linear-gradient(180deg,rgba(255,255,255,.08),rgba(255,255,255,.03));transition:background-color var(--dur-base) var(--ease-out)}
.lum::after{background:radial-gradient(260px circle at var(--mx,50%) var(--my,0%),rgba(242,251,255,.95),rgba(0,172,229,.9) 24%,rgba(0,172,229,0) 70%);opacity:0;transition:opacity var(--dur-base) var(--ease-out)}
.lum.luz::after{opacity:1}
.lum.hov::before{background:rgba(0,172,229,.35)}
.lum.hov{box-shadow:0 0 44px -14px rgba(0,172,229,.5)}

/* ---------- S02 · hero (referência aigentx): luz de cima, grade fina, marcas nos cantos; título grande embaixo à esquerda, texto e CTA à direita ---------- */
.hx{position:relative;min-height:max(100svh,820px);display:flex;flex-direction:column;justify-content:flex-end;padding:120px 0 36px;background:var(--bg);overflow:hidden;isolation:isolate}
.hx-luz{position:absolute;inset:0;z-index:-3;pointer-events:none;background:radial-gradient(130% 100% at calc(50% + var(--x,0px)) -22%,rgba(0,172,229,.9) 0%,rgba(0,150,199,.58) 22%,rgba(0,117,156,.3) 40%,rgba(0,90,120,.1) 58%,rgba(5,5,5,0) 72%),radial-gradient(60% 34% at calc(50% + var(--x,0px)) -8%,rgba(191,239,255,.5) 0%,rgba(127,216,245,0) 70%)}
.hx-grade{position:absolute;inset:0;z-index:-2;pointer-events:none;background-image:linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px);background-size:72px 72px;background-position:center top;-webkit-mask-image:radial-gradient(80% 70% at 50% 20%,#000 0%,rgba(0,0,0,.5) 50%,transparent 85%);mask-image:radial-gradient(80% 70% at 50% 20%,#000 0%,rgba(0,0,0,.5) 50%,transparent 85%)}
.hx-esfera{position:absolute;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none}
.hx-fundo{position:absolute;left:0;right:0;bottom:0;height:260px;z-index:-1;pointer-events:none;background:linear-gradient(180deg,rgba(5,5,5,0),var(--bg))}
.hx-cantos{position:absolute;inset:96px 0 24px;pointer-events:none}
.hx-cantos .wrap{position:relative;height:100%}
.hx-cantos i{position:absolute;width:13px;height:13px}
.hx-cantos i::before,.hx-cantos i::after{content:"";position:absolute;background:rgba(255,255,255,.4)}
.hx-cantos i::before{left:6px;top:0;width:1px;height:13px}
.hx-cantos i::after{top:6px;left:0;height:1px;width:13px}
.hx-cantos i:nth-child(1){left:max(clamp(16px,5.5vw,80px),env(safe-area-inset-left,0px));top:0;transform:translate(-6px,-6px)}
.hx-cantos i:nth-child(2){right:max(clamp(16px,5.5vw,80px),env(safe-area-inset-right,0px));top:0;transform:translate(6px,-6px)}
.hx-cantos i:nth-child(3){left:max(clamp(16px,5.5vw,80px),env(safe-area-inset-left,0px));bottom:0;transform:translate(-6px,6px)}
.hx-cantos i:nth-child(4){right:max(clamp(16px,5.5vw,80px),env(safe-area-inset-right,0px));bottom:0;transform:translate(6px,6px)}
.hx > .wrap{width:100%;min-width:0}
.hx-conf{min-width:0}
.hx-txt{align-items:start;row-gap:32px}
.hx-tit{grid-column:1/9;display:flex;flex-direction:column;align-items:flex-start;gap:22px}
.hx-tit .ln{display:block}
.hx-h1{letter-spacing:var(--text-display--letter-spacing);line-height:var(--text-h1--line-height)}
.olho{font-size:var(--text-small);font-weight:500;background:linear-gradient(92deg,var(--color-light-core) 0%,var(--color-light-near) 50%,var(--brand) 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.hx-dir{grid-column:9/13;display:flex;flex-direction:column;align-items:flex-start;gap:24px}
.hx-dir .lead{font-size:var(--text-body)}
.hx-dir small{font-size:var(--text-caption);color:var(--fg-subtle)}
.hx-conf{margin-top:48px;display:flex;flex-direction:column;align-items:center;gap:22px}
.hx-conf p{font-size:var(--text-small);color:var(--fg-muted)}
.hx-conf .marquee{width:100%}
/* CTA com a luz na borda: dá uma volta quando aparece e gira com o cursor sobre ele (9.5) */
.btn-luz{overflow:hidden;isolation:isolate;background:transparent}
.btn-luz::before{content:"";position:absolute;left:50%;top:50%;width:300%;aspect-ratio:1;z-index:-2;transform:translate(-50%,-50%) rotate(0deg);background:conic-gradient(from 0deg,rgba(0,172,229,0) 0deg,rgba(0,172,229,0) 250deg,var(--color-light-near) 310deg,var(--color-light-core) 340deg,rgba(0,172,229,0) 360deg);animation:volta var(--dur-cinematic) var(--ease-in-out) var(--dur-slow) 1 both}
.btn-luz::after{content:"";position:absolute;inset:2px;z-index:-1;border-radius:inherit;background:var(--brand)}
.btn-luz:hover::before{animation:volta var(--dur-cinematic) linear infinite}
@keyframes volta{to{transform:translate(-50%,-50%) rotate(360deg)}}

/* ---------- S04 · agentes (referência taskxen): três cards alternados, texto de um lado e o agente em ação do outro ---------- */
.cards-ag{display:flex;flex-direction:column;gap:24px}
.c-ag{padding:56px;align-items:center;row-gap:40px}
.c-ag .tx{grid-column:1/6;display:flex;flex-direction:column;align-items:flex-start;gap:18px}
.c-ag .vis{grid-column:7/13}
.c-ag.inv .tx{grid-column:8/13;grid-row:1}
.c-ag.inv .vis{grid-column:1/7;grid-row:1}
.c-ag .tx > p{color:var(--fg-muted)}
.ags{list-style:none;margin:6px 0 0;padding:0;width:100%;border-top:1px solid var(--border)}
.ags li{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:13px 0;border-bottom:1px solid var(--border)}
.ags b{font-weight:500;font-size:var(--text-small);flex:none}
.ags span{font-size:var(--text-caption);color:var(--fg-subtle);text-align:right}
.palco{position:relative;border-radius:var(--radius-lg);background:radial-gradient(70% 60% at 50% 0%,rgba(0,172,229,.16),rgba(0,172,229,0) 70%),var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.07);padding:28px;min-height:420px;display:flex;flex-direction:column;justify-content:center}
.palco .pts{display:flex;justify-content:center;gap:6px;margin-top:20px}
.palco .pts i{width:6px;height:6px;border-radius:50%;background:rgba(255,255,255,.2)}
.palco .pts i.on{background:var(--brand)}
.jan{border-radius:var(--radius-lg);background:rgba(11,11,11,.92);box-shadow:inset 0 0 0 1px rgba(255,255,255,.1),0 30px 60px -24px rgba(5,5,5,.9)}
.jan-h{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 18px;border-bottom:1px solid var(--border)}
.jan-h .ag{display:flex;align-items:center;gap:12px}
.jan-h .ag b{font-weight:500;font-size:var(--text-small)}
.jan .cir{width:32px;height:32px;border-radius:50%;flex:none;display:grid;place-items:center;background:var(--brand);color:var(--on-brand)}
.jan .cir .ico{width:16px;height:16px}
/* vendas: conversa */
.msgs{padding:18px;display:flex;flex-direction:column;gap:10px;min-height:300px}
.msg{max-width:84%;padding:11px 15px;border-radius:var(--radius-lg);font-size:var(--text-small);line-height:1.5;opacity:0;transform:translateY(8px);transition:opacity var(--dur-base) var(--ease-out),transform var(--dur-base) var(--ease-out)}
.msg.on{opacity:1;transform:none}
.msg.cli{align-self:flex-end;background:var(--color-ink-800);color:var(--fg)}
.msg.age{align-self:flex-start;background:rgba(0,172,229,.12);box-shadow:inset 0 0 0 1px rgba(0,172,229,.3);color:var(--fg)}
.msg.sis{align-self:center;max-width:none;display:inline-flex;align-items:center;gap:8px;padding:8px 14px;border-radius:var(--radius-pill);background:none;box-shadow:inset 0 0 0 1px var(--border);font-family:var(--font-mono);font-size:var(--text-mono-micro);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--brand-text)}
.msg.sis .ico{width:13px;height:13px}
.msg .car{display:inline-block;width:2px;height:1em;margin-left:2px;vertical-align:-2px;background:var(--brand);animation:pisca var(--dur-cinematic) steps(1) infinite}
@keyframes pisca{50%{opacity:0}}
.jan-p{display:flex;align-items:center;gap:10px;padding:12px 18px;border-top:1px solid var(--border);color:var(--fg-subtle);font-size:var(--text-caption)}
.jan-p span{flex:1}
.rep{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 12px;border:0;border-radius:var(--radius-pill);background:none;box-shadow:inset 0 0 0 1px var(--border);color:var(--fg-muted);font-size:var(--text-caption);cursor:pointer;transition:color var(--dur-fast),box-shadow var(--dur-fast)}
.rep:hover{color:var(--fg);box-shadow:inset 0 0 0 1px var(--border-strong)}
.rep .ico{width:13px;height:13px}
/* operações: leitura de documento */
.doc{display:grid;grid-template-columns:150px 1fr;gap:18px;padding:18px}
.folha{border-radius:var(--radius-md);background:var(--color-ink-850);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08);padding:16px 14px;display:flex;flex-direction:column;gap:7px;position:relative;overflow:hidden}
.folha i{height:5px;border-radius:var(--radius-xs);background:rgba(255,255,255,.12)}
.folha i.m{background:rgba(0,172,229,.55)}
.folha .scan{position:absolute;left:0;right:0;height:28px;top:-28px;background:linear-gradient(180deg,rgba(0,172,229,0),rgba(0,172,229,.22),rgba(0,172,229,0))}
.doc.on .folha .scan{animation:scan var(--dur-cinematic) var(--ease-in-out) 2 both}
@keyframes scan{to{top:100%}}
.campos{display:flex;flex-direction:column}
.campo{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:46px;border-bottom:1px solid var(--border);font-size:var(--text-small);color:var(--fg-muted);opacity:0;transform:translateX(8px);transition:opacity var(--dur-base) var(--ease-out),transform var(--dur-base) var(--ease-out)}
.campo:last-child{border-bottom:0}
.campo b{font-weight:500;color:var(--fg);text-align:right}
.doc.on .campo{opacity:1;transform:none}
/* decisão: BI conversacional */
.bi{padding:18px;display:flex;flex-direction:column;gap:16px}
.bi .msg{opacity:1;transform:none}
.barras{display:flex;flex-direction:column;gap:10px}
.barra{display:grid;grid-template-columns:96px 1fr 44px;align-items:center;gap:12px;font-size:var(--text-caption);color:var(--fg-muted)}
.barra .t{height:10px;border-radius:var(--radius-xs);background:rgba(255,255,255,.06);overflow:hidden}
.barra .t i{display:block;height:100%;width:0;border-radius:inherit;background:linear-gradient(90deg,var(--color-rumo-800),var(--brand));transition:width var(--dur-cinematic) var(--ease-out)}
.barra b{font-weight:500;color:var(--fg);text-align:right;font-family:var(--font-mono)}

/* ---------- S10 · integração (referência taskxen): título central, diagrama e CTA ---------- */
.diag{max-width:920px;margin:0 auto;padding:40px}
.diag svg{display:block;width:100%;height:auto}
.diag .ln{fill:none;stroke:rgba(127,216,245,.22);stroke-width:1.2;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset var(--dur-cinematic) var(--ease-out),stroke var(--dur-fast) var(--ease-out)}
.diag.on .ln{stroke-dashoffset:0}
.diag .ln.acesa{stroke:var(--brand);stroke-width:1.6}
.diag .nd rect{fill:var(--color-ink-950);stroke:rgba(255,255,255,.12);transition:stroke var(--dur-fast) var(--ease-out)}
.diag .nd text{fill:var(--fg-muted);font-family:var(--font-mono);font-size:13px;letter-spacing:.04em;text-transform:uppercase}
.diag .nd:hover rect,.diag .nd.acesa rect{stroke:var(--brand)}
.diag .nd:hover text,.diag .nd.acesa text{fill:var(--fg)}
.diag .hub circle{fill:var(--brand)}
.diag .hub .anel{fill:none;stroke:rgba(0,172,229,.35);stroke-width:1}
.diag .hub text{fill:var(--on-brand);font-family:var(--font-sans);font-size:15px;font-weight:500}
.diag .tit{fill:var(--fg-subtle);font-family:var(--font-mono);font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.centro{display:flex;justify-content:center;margin-top:40px}

/* ---------- S10 · diferenciais (referência taskxen): grade 3 × 2 de ícone e texto ---------- */
.grade6{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:72px;row-gap:56px}
.g6{display:flex;flex-direction:column;align-items:flex-start;gap:12px}
.g6 .cir{width:48px;height:48px;border-radius:50%;display:grid;place-items:center;margin-bottom:8px;background:radial-gradient(circle at 30% 25%,var(--color-ink-800),var(--color-ink-950) 70%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14);color:var(--brand);transition:background-color var(--dur-fast) var(--ease-out),color var(--dur-fast) var(--ease-out),box-shadow var(--dur-base) var(--ease-out)}
.g6 .cir .ico{width:20px;height:20px}
.g6:hover .cir{background:var(--brand);color:var(--on-brand);box-shadow:0 0 0 6px rgba(0,172,229,.12),0 0 28px -6px rgba(0,172,229,.7)}
.g6 b{font-weight:500;font-size:var(--text-h4);line-height:var(--text-h4--line-height)}
.g6 p{color:var(--fg-muted);font-size:var(--text-small)}

/* ---------- S07 · Sófi em operação (referência taskxen, depoimento fixo): o quadro fica parado e a rolagem troca as etapas ---------- */
.trilho{position:relative;height:300vh}
.pino{position:sticky;top:80px;height:calc(100vh - 80px);display:flex;align-items:center}
.pino .wrap{width:100%}
.sofi{align-items:center}
.sofi .l{grid-column:1/6;display:flex;flex-direction:column;align-items:flex-start;gap:20px}
.sofi .l > p{color:var(--fg-muted)}
.quem{display:flex;flex-wrap:wrap;gap:8px;margin-top:4px}
.quem span{height:32px;padding:0 14px;display:inline-flex;align-items:center;border-radius:var(--radius-pill);box-shadow:inset 0 0 0 1px var(--border);font-size:var(--text-caption);color:var(--fg-muted)}
.passos-s{display:flex;gap:8px;margin-top:8px}
.passos-s button{height:36px;padding:0 16px;border:0;border-radius:var(--radius-pill);background:none;box-shadow:inset 0 0 0 1px var(--border);font-size:var(--text-caption);color:var(--fg-muted);cursor:pointer;transition:background-color var(--dur-fast),color var(--dur-fast),box-shadow var(--dur-fast)}
.passos-s button[aria-current="true"]{background:var(--brand);color:var(--on-brand);box-shadow:none}
.fluxo-s{grid-column:7/13;padding:36px;display:grid;grid-template-columns:1fr auto 1fr auto 1fr;align-items:center;gap:16px;min-height:420px}
.fs-col{display:flex;flex-direction:column;gap:8px}
.fs-col .tag{margin-bottom:6px}
.fs-in{display:flex;align-items:center;gap:10px;height:40px;padding:0 14px;border-radius:var(--radius-pill);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08);font-size:var(--text-small);color:var(--fg-subtle);transition:color var(--dur-base),box-shadow var(--dur-base)}
.fs-in .ico{width:14px;height:14px}
.fs-seta{color:var(--fg-subtle);transition:color var(--dur-base)}
.fs-seta .ico{width:18px;height:18px}
.fs-meio{display:grid;place-items:center;gap:10px;text-align:center;opacity:.35;transition:opacity var(--dur-base) var(--ease-out)}
.fs-meio .cir{width:72px;height:72px;border-radius:50%;display:grid;place-items:center;background:var(--color-ink-800);color:var(--fg-muted);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14);transition:background-color var(--dur-base),color var(--dur-base),box-shadow var(--dur-base)}
.fs-meio .cir .ico{width:28px;height:28px}
.fs-meio b{font-weight:500}
.fluxo-s[data-p="0"] .fs-in,.fluxo-s[data-p="1"] .fs-in,.fluxo-s[data-p="2"] .fs-in{color:var(--fg);box-shadow:inset 0 0 0 1px rgba(0,172,229,.45)}
.fluxo-s[data-p="0"] .fs-in .ico{color:var(--brand)}
.fluxo-s[data-p="1"] .s1,.fluxo-s[data-p="2"] .s1,.fluxo-s[data-p="2"] .s2{opacity:1}
.fluxo-s[data-p="1"] .a1,.fluxo-s[data-p="2"] .a1,.fluxo-s[data-p="2"] .a2{color:var(--brand)}
.fluxo-s[data-p="1"] .s1 .cir,.fluxo-s[data-p="2"] .s2 .cir{background:var(--brand);color:var(--on-brand);box-shadow:0 0 0 8px rgba(0,172,229,.1),0 0 40px -6px rgba(0,172,229,.7)}
.fs-leg{grid-column:1/-1;text-align:center;color:var(--fg-muted);font-size:var(--text-small);min-height:1.5em}

/* ---------- S11 · CTA final (referência taskxen): selos, título e o formulário ---------- */
.selos{display:flex;justify-content:center;gap:10px;flex-wrap:wrap}
.selos span{display:inline-flex;align-items:center;gap:8px;height:32px;padding:0 14px;border-radius:var(--radius-pill);box-shadow:inset 0 0 0 1px var(--border);font-size:var(--text-caption);color:var(--fg-muted)}
.selos span .ico{width:13px;height:13px;color:var(--brand)}

'''

resp = r'''/* ---------- responsivo ---------- */
@media (max-width:1100px){
  .nav-links{display:none}
  .foot{grid-template-columns:1fr 1fr 1fr}
  .foot .brand{grid-column:1/-1}
  .hx-tit{grid-column:1/-1}
  .hx-dir{grid-column:1/8}
  .grade6{grid-template-columns:1fr 1fr;column-gap:48px}
  .fluxo-s{grid-template-columns:1fr;justify-items:stretch}
  .fs-seta{justify-self:center;transform:rotate(90deg)}
}
@media (max-width:960px){
  .c-ag .tx,.c-ag .vis,.c-ag.inv .tx,.c-ag.inv .vis,.sofi .l,.fluxo-s,.cf-t,.cf-v{grid-column:1/-1;grid-row:auto}
  .c-ag{padding:28px}
  .fluxo-s{margin-top:40px}
  .trilho{height:auto}
  .pino{position:relative;top:auto;height:auto;padding-block:var(--section-y)}
  .passos-s{display:none}
  .cf-v{margin-top:28px}
  .cf-p{padding:28px;min-height:0}
  .cf-nav{grid-template-columns:1fr 1fr;row-gap:28px}
  .cf-linha{display:none}
}
@media (max-width:640px){
  .nav-right .ai,.nav-right .btn{display:none}
  .menu-btn{display:inline-flex}
  .nav .wrap{gap:16px}
  .hx{min-height:0;padding-top:370px}
  .hx-dir{grid-column:1/-1}
  .hx-cantos{display:none}
  .grade6{grid-template-columns:1fr}
  .doc{grid-template-columns:1fr}
  .folha{display:none}
  .palco{padding:16px;min-height:0}
  .diag{padding:20px}
  .chips i{padding:0 10px}
  .form{padding:24px;grid-template-columns:1fr}
  .foot{grid-template-columns:1fr 1fr}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important}
  .js .rv{opacity:1;transform:none}
  .msg,.campo{opacity:1;transform:none}
  .diag .ln{stroke-dashoffset:0}
}
</style></head><body>

<div class="texture" aria-hidden="true"><span class="lines"></span><span class="grain"></span></div>
<!--MENU-->

<main id="top">

'''

# ------------------------------------------------------------------ hero
LOGOS = [('mercantil', 'Banco Mercantil', 155), ('santander', 'Santander', 155), ('bs2', 'Banco BS2', 155), ('ole-consignado', 'Olé Consignado', 155), ('mrv', 'MRV Engenharia', 155),
         ('grupo-barigui', 'Grupo Barigui', 155), ('hexagon', 'Hexagon', 155), ('carbel', 'Carbel', 154), ('augusto-cury', 'Augusto Cury', 155)]
def logos(alt=True):
    return ''.join('<img src="../../assets/clientes/%s.png" alt="%s" width="%d" height="36" loading="lazy">' % (f, a if alt else '', w) for f, a, w in LOGOS)

hero = r'''<!-- S02 · Hero de página interna (referência aigentx): luz de cima, grade, título embaixo à esquerda, CTA à direita e clientes -->
<section class="hx" id="hero" aria-labelledby="thT">
  <div class="hx-luz" id="hxLuz" aria-hidden="true"></div>
  <div class="hx-grade" aria-hidden="true"></div>
  <canvas class="hx-esfera" id="esfera" aria-hidden="true"></canvas>
  <div class="hx-fundo" aria-hidden="true"></div>
  <div class="hx-cantos" aria-hidden="true"><div class="wrap"><i></i><i></i><i></i><i></i></div></div>
  <div class="wrap">
    <div class="g12 hx-txt">
      <div class="hx-tit rv">
        <span class="olho">Inteligência artificial · Rumo AI</span>
        <h1 class="h1 hx-h1" id="thT"><span class="ln">Não usamos IA.</span><span class="ln tone">Nós construímos com ela.</span></h1>
      </div>
      <div class="hx-dir rv">
        <p class="lead">Ecossistemas de agentes inteligentes construídos sob medida, que aprendem com os seus dados e seguem o seu processo.</p>
        <a class="btn btn-primary btn-luz" href="#proposta">Quero meu diagnóstico ''' + SETA + r'''</a>
        <small>Diagnóstico gratuito, antes de qualquer contratação.</small>
      </div>
    </div>
    <div class="hx-conf rv">
      <p>Empresas que confiam na Rumo</p>
      <div class="marquee"><div class="track"><div class="set">''' + logos() + r'''</div><div class="set" aria-hidden="true">''' + logos(False) + r'''</div></div></div>
    </div>
  </div>
</section>

'''

# ------------------------------------------------------------------ agentes em três cards alternados
AREAS = [
 ('Vendas e marketing', 'Leads atendidos', '24 horas por dia.', 'Agentes que qualificam, prospectam, precificam e testam anúncios, e entregam clientes prontos para o time comercial.', [
   ('Qualificador 24/7', 'WhatsApp e voz'), ('Social selling', 'Instagram'), ('Precificação dinâmica', 'Preço em tempo real'), ('Marketing preditivo', 'Anúncios testados')]),
 ('Operações e processos', 'Tarefas repetitivas', 'fora da fila da equipe.', 'Agentes que leem documentos e e-mails, atendem com contexto, fazem a triagem de currículos e analisam contratos.', [
   ('RPA cognitivo', 'Documentos e e-mails'), ('Suporte nível humano', 'Empatia e memória'), ('Recrutamento', 'Triagem e entrevistas'), ('Análise contratual', 'Cláusulas e termos')]),
 ('Inteligência e decisão', 'Decisões com os dados', 'que você já tem.', 'Agentes que antecipam churn e demanda, monitoram a marca, conversam com os seus dados e detectam fraudes.', [
   ('Análise preditiva', 'Churn, demanda e LTV'), ('Análise de sentimento', 'Reputação nas redes'), ('BI conversacional', 'Relatórios por texto'), ('Segurança e fraude', 'Comportamento suspeito')]),
]
vis_vendas = r'''<div class="jan" id="cons"><div class="jan-h"><div class="ag"><span class="cir">''' + svg(I['bot']) + r'''</span><div><b>Qualificador 24/7</b><br><span class="tag">WhatsApp</span></div></div><span class="tag">// exemplo</span></div>
            <div class="msgs" id="msgs">
              <div class="msg cli" data-t="Quero entender como funciona para a minha empresa."></div>
              <div class="msg age" data-t="Claro. Quantas pessoas atendem os seus clientes hoje?"></div>
              <div class="msg cli" data-t="Somos quatro, e o WhatsApp não para."></div>
              <div class="msg age" data-t="Entendi. Registrei o seu contato e agendei uma conversa com o time comercial."></div>
              <div class="msg sis">''' + svg(CHK) + r'''Lead qualificado · enviado ao CRM</div>
            </div>
            <div class="jan-p"><span>Conversa ilustrativa.</span><button class="rep" type="button" id="consRep" hidden>''' + svg(I['refresh']) + r'''Repetir</button></div></div>'''
folha = ''.join('<i%s style="width:%d%%"></i>' % (' class="m"' if k in (2, 6, 10) else '', w) for k, w in enumerate([92, 80, 88, 70, 95, 84, 76, 90, 64, 86, 72, 58]))
CAMPOS = [('Tipo', 'Contrato de serviço'), ('Vigência', '24 meses'), ('Reajuste', 'Anual'), ('Rescisão', 'Aviso de 30 dias'), ('Ponto de atenção', 'Multa na cláusula 9')]
vis_ops = (r'''<div class="jan"><div class="jan-h"><div class="ag"><span class="cir">''' + svg(I['file']) + r'''</span><div><b>Análise contratual</b><br><span class="tag">contrato.pdf</span></div></div><span class="tag">// exemplo</span></div>
            <div class="doc" id="doc"><div class="folha" aria-hidden="true">''' + folha + r'''<span class="scan"></span></div><div class="campos">'''
           + ''.join('<div class="campo"><span>%s</span><b>%s</b></div>' % c for c in CAMPOS) + r'''</div></div>
            <div class="jan-p"><span>Leitura ilustrativa de um contrato em PDF.</span></div></div>''')
BARRAS = [('Varejo', 72), ('Serviços', 54), ('Indústria', 38), ('Saúde', 26), ('Educação', 18)]
vis_dec = (r'''<div class="jan"><div class="jan-h"><div class="ag"><span class="cir">''' + svg(I['chart']) + r'''</span><div><b>BI conversacional</b><br><span class="tag">Seus dados</span></div></div><span class="tag">// exemplo</span></div>
            <div class="bi" id="bi"><div class="msg cli">Quais segmentos têm mais risco de cancelar este mês?</div><div class="msg age">Aqui está o risco de churn por segmento, com base nos últimos 90 dias:</div><div class="barras">'''
           + ''.join('<div class="barra"><span>%s</span><span class="t"><i data-w="%d"></i></span><b>%d%%</b></div>' % (n, v, v) for n, v in BARRAS) + r'''</div></div>
            <div class="jan-p"><span>Dados ilustrativos.</span></div></div>''')
VIS = [vis_vendas, vis_ops, vis_dec]
cards = ''
for k, (area, t1, t2, txt, ags) in enumerate(AREAS):
    pts = ''.join('<i%s></i>' % (' class="on"' if j == k else '') for j in range(3))
    cards += ('      <article class="c-ag cd lum g12%s rv" aria-labelledby="agA%d">\n' % (' inv' if k == 1 else '', k)
              + '        <div class="tx"><span class="micro-l">%02d · %s</span><h3 class="h2" id="agA%d">%s <span class="tone">%s</span></h3><p>%s</p>' % (k + 1, area, k, t1, t2, txt)
              + '<ul class="ags">' + ''.join('<li><b>%s</b><span>%s</span></li>' % a for a in ags) + '</ul>'
              + '<a class="link" href="#proposta" data-area="%s">Quero um agente de %s %s</a></div>\n' % (area, area.split(' ')[0].lower(), SETA)
              + '        <div class="vis"><div class="palco">' + VIS[k] + '<div class="pts" aria-hidden="true">' + pts + '</div></div></div>\n'
              + '      </article>\n')
agentes = r'''<!-- S04 · Serviços: os agentes, em três cards alternados por área -->
<section class="sec" id="agentes" aria-labelledby="agT">
  <div class="wrap">
    <div class="cab rv">
      <span class="micro-l">Agentes inteligentes</span>
      <h2 class="h2" id="agT">Da eficiência operacional <span class="tone">à disrupção de mercado.</span></h2>
      <p class="lead">Enquanto muitos só integram ferramentas prontas, a Rumo constrói agentes que operam de forma autônoma, aprendem com os dados e seguem o seu processo.</p>
    </div>
    <div class="cards-ag">
''' + cards + r'''    </div>
  </div>
</section>

'''

# ------------------------------------------------------------------ integração
CANAIS = ['WhatsApp', 'Voz', 'E-mail', 'Instagram']
SIST = ['ERP', 'CRM', 'Legado', 'Nuvem']
ys = [90, 170, 250, 330]
nodes = lines = ''
for i, (c, y) in enumerate(zip(CANAIS, ys)):
    nodes += '<g class="nd" data-n="c%d"><rect x="10" y="%d" width="140" height="40" rx="20"/><text x="80" y="%d" text-anchor="middle">%s</text></g>' % (i, y - 20, y + 5, c)
    lines += '<path class="ln" data-n="c%d" pathLength="1" d="M150 %d C 210 %d, 230 210, 262 210"/>' % (i, y, y)
for i, (c, y) in enumerate(zip(SIST, ys)):
    nodes += '<g class="nd" data-n="s%d"><rect x="450" y="%d" width="140" height="40" rx="20"/><text x="520" y="%d" text-anchor="middle">%s</text></g>' % (i, y - 20, y + 5, c)
    lines += '<path class="ln" data-n="s%d" pathLength="1" d="M338 210 C 370 210, 390 %d, 450 %d"/>' % (i, y, y)
diag = ('<svg viewBox="0 0 600 420" role="img" aria-label="Canais (WhatsApp, voz, e-mail e Instagram) ligados aos agentes da Rumo AI, que se conectam ao ERP, ao CRM, a sistemas legados e à nuvem">'
        '<text class="tit" x="80" y="40" text-anchor="middle">Canais</text><text class="tit" x="300" y="40" text-anchor="middle">Agentes</text><text class="tit" x="520" y="40" text-anchor="middle">Seus sistemas</text>'
        + lines + nodes + '<g class="hub"><circle class="anel" cx="300" cy="210" r="56"/><circle cx="300" cy="210" r="40"/><text x="300" y="215" text-anchor="middle">Rumo AI</text></g></svg>')
integ = r'''<!-- S10 · Diferenciais: integração aos sistemas que a empresa já usa -->
<section class="sec" id="integracao" aria-labelledby="inT">
  <div class="wrap">
    <div class="cab rv">
      <span class="micro-l">Integração</span>
      <h2 class="h2" id="inT">Conecta ao que a sua empresa <span class="tone">já usa.</span></h2>
      <p class="lead">ERP, CRM, sistema legado ou nuvem: os agentes entram no fluxo que já existe, pelos canais que os seus clientes já usam.</p>
    </div>
    <div class="diag cd lum rv" id="diag">''' + diag + r'''</div>
    <div class="centro rv"><a class="btn btn-secondary" href="#proposta">Conectar os meus sistemas ''' + SETA + r'''</a></div>
  </div>
</section>

'''

G6 = [
 ('code', 'Especialistas em software e dados', 'Soluções integradas de verdade aos seus sistemas.'),
 ('sliders', 'Modelos personalizáveis e treináveis', 'Agentes que se adaptam à sua realidade, e não o contrário.'),
 ('shield', 'Um ecossistema que é seu', 'O agente e os dados ficam com a sua empresa, sem depender de plataformas de terceiros.'),
 ('clock', 'Atendimento 24/7 multicanal', 'Agentes que atendem pelo WhatsApp, por voz e por outros canais, a qualquer hora.'),
 ('layers', 'Stack de IA atual', 'n8n, Python, GPT-4, Claude, Gemini, Evolution API, Redis e PostgreSQL.'),
 ('pulse', 'TI de missão crítica desde 1997', 'Quase três décadas desenvolvendo e sustentando sistemas para bancos, seguradoras, indústrias e saúde digital.'),
]
grade = r'''<!-- S10 · Diferenciais: IA com propósito, tecnologia e contexto -->
<section class="sec" id="diferenciais" aria-labelledby="dfT">
  <div class="wrap">
    <div class="cab rv">
      <span class="micro-l">Por que a Rumo AI</span>
      <h2 class="h2" id="dfT">IA com propósito, <span class="tone">tecnologia e contexto.</span></h2>
    </div>
    <div class="grade6">
''' + ''.join('      <div class="g6 rv"><span class="cir">%s</span><b>%s</b><p>%s</p></div>\n' % (svg(I[k]), t, d) for k, t, d in G6) + r'''    </div>
  </div>
</section>

'''

ENT = [('mic', 'Áudio'), ('video', 'Vídeo'), ('image', 'Print'), ('file', 'PDF'), ('chat', 'Texto')]
LEG = ['Chega um áudio, um vídeo, um print, um PDF ou uma mensagem.', 'A Sófi entende o pedido e faz a triagem.', 'Um especialista recebe a conversa já organizada.']
sofi = r'''<!-- S07 · Produtos: a Sófi em operação, num quadro fixo que a rolagem avança -->
<section class="sec" id="sofi" aria-labelledby="sfT" style="padding-block:0">
  <div class="trilho" id="trilho">
    <div class="pino">
      <div class="wrap">
        <div class="g12 sofi">
          <div class="l">
            <span class="micro-l">Em operação</span>
            <h2 class="h2" id="sfT">A Sófi já atende <span class="tone">clientes e o time da Rumo.</span></h2>
            <p>Assistente virtual humanizada e multicanal, com foco em WhatsApp. Interpreta áudios, vídeos, prints, PDFs e mensagens de texto e faz a triagem antes de passar a conversa para um especialista.</p>
            <div class="quem" aria-label="Quem a Sófi atende"><span>Startvet</span><span>SGAE</span><span>PriceFleet</span><span>Genial</span><span>Carbel</span><span>Barigui</span><span>RH e Infraestrutura da Rumo</span></div>
            <div class="passos-s" role="group" aria-label="Etapas da Sófi"><button type="button" data-p="0" aria-current="true">1 · Chega</button><button type="button" data-p="1">2 · Triagem</button><button type="button" data-p="2">3 · Especialista</button></div>
          </div>
          <div class="fluxo-s cd lum" id="fluxoS" data-p="0">
            <div class="fs-col"><span class="tag">Chega</span>''' + ''.join('<span class="fs-in">%s%s</span>' % (svg(I[k]), t) for k, t in ENT) + r'''</div>
            <span class="fs-seta a1" aria-hidden="true">''' + SETA + r'''</span>
            <div class="fs-meio s1"><span class="cir">''' + svg(I['bot']) + r'''</span><b>Sófi</b><span class="tag">Triagem</span></div>
            <span class="fs-seta a2" aria-hidden="true">''' + SETA + r'''</span>
            <div class="fs-meio s2"><span class="cir">''' + svg(I['user']) + r'''</span><b>Especialista</b><span class="tag">Atende</span></div>
            <p class="fs-leg" id="fsLeg" aria-live="polite">''' + LEG[0] + r'''</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

'''

ck = '<span class="ck">' + svg(CHK) + '</span>'
row = lambda t: '<div class="cf-r"><span class="l">' + ck + t + '</span></div>'
ETAPAS = [
 ('Diagnóstico gratuito', 'Você e Rumo', 'Um especialista entende o seu processo e aponta onde um agente gera mais resultado.',
  '<div class="cf-hd"><span class="tag">// diagnóstico · exemplo</span><span class="tag">Gratuito</span></div>' + row('Processo mapeado com a sua equipe') + row('Ponto de maior ganho identificado') + row('Agente recomendado para começar')),
 ('MVP do agente', 'Rumo', 'O primeiro agente roda em um recorte do processo, para validar com uso real antes de crescer.',
  '<div class="cf-hd"><span class="tag">// mvp · exemplo</span><span class="tag">Rumo</span></div>' + row('Recorte do processo definido') + row('Agente treinado com os seus dados') + row('Teste com uso real')),
 ('Entrada na operação', 'Rumo', 'O agente passa a trabalhar no fluxo da sua equipe, no dia a dia.',
  '<div class="cf-hd"><span class="tag">// operação · exemplo</span><span class="tag">Rumo</span></div>' + row('Canal de atendimento conectado') + row('Registros entrando no CRM') + row('Equipe usando no dia a dia')),
 ('Evolução contínua', 'Contínuo', 'O agente evolui junto com o uso, com acompanhamento contínuo da Rumo.',
  '<div class="cf-hd"><span class="tag">// acompanhamento · exemplo</span><span class="tag">Contínuo</span></div>' + row('Uso e resultados monitorados') + row('Ajustes no treinamento') + row('Novas tarefas para o agente')),
]
nav = ''.join('<button class="cf-s" type="button" role="tab" id="cfS%d" aria-controls="cfP%d" aria-selected="%s" tabindex="%s"><span class="n">%02d</span><span>%s</span><span class="tag">%s</span></button>'
              % (i + 1, i + 1, 'true' if i == 0 else 'false', '0' if i == 0 else '-1', i + 1, t, q) for i, (t, q, _, _) in enumerate(ETAPAS))
pans = ''.join('      <div class="cf-p" role="tabpanel" id="cfP%d" aria-labelledby="cfS%d"%s><div class="cf-t"><span class="num">%02d / 04</span><h3 class="h3">%s</h3><p>%s</p></div><div class="cf-v"><div class="cf-card">%s</div></div></div>\n'
               % (i + 1, i + 1, '' if i == 0 else ' hidden', i + 1, t, d, v) for i, (t, _, d, v) in enumerate(ETAPAS))
como = r'''<!-- S05 · Narrativa: como funciona, em quatro etapas interativas -->
<section class="sec" id="como-funciona" aria-labelledby="hwT">
  <div class="wrap">
    <div class="cab rv">
      <span class="micro-l">Como funciona</span>
      <h2 class="h2" id="hwT">Do diagnóstico ao agente <span class="tone">em operação.</span></h2>
      <p class="lead">Quatro etapas, do primeiro recorte ao agente rodando na sua operação. Clique para ver cada uma.</p>
    </div>
    <div class="cf-nav rv" role="tablist" aria-label="Etapas"><span class="cf-linha" aria-hidden="true"><i id="cfLinha"></i></span>''' + nav + r'''</div>
    <div class="cd">
''' + pans + r'''    </div>
  </div>
</section>

'''

FAQ = [
 ('Preciso trocar os meus sistemas?', 'Não. A Rumo conecta a IA a ERPs, CRMs e sistemas legados com uma integração não invasiva, sem reestruturar a infraestrutura e sem parar a operação.'),
 ('Os agentes desta página são prontos?', 'São pontos de partida. Cada agente é construído e treinado sob medida para o processo, os dados e os sistemas da sua empresa.'),
]
PM = '<span class="pm" aria-hidden="true"><svg class="ico" viewBox="0 0 24 24"><path d="M12 5v14"/><path d="M5 12h14"/></svg></span>'
faq = ('<!-- S13 · Perguntas frequentes -->\n<section class="sec" id="faq" aria-labelledby="fqT">\n  <div class="wrap">\n'
       '    <div class="cab rv"><span class="micro-l">Perguntas frequentes</span><h2 class="h2" id="fqT">Perguntas, <span class="tone">respondidas.</span></h2></div>\n    <div class="faq rv">\n'
       + ''.join('      <div class="qa%s"><h3><button class="qa-q" type="button" aria-expanded="%s" aria-controls="a%d">%s%s</button></h3><div class="qa-a" id="a%d" role="region"><div><p>%s</p></div></div></div>\n'
                 % (' open' if i == 0 else '', 'true' if i == 0 else 'false', i, q, PM, i, a) for i, (q, a) in enumerate(FAQ))
       + '    </div>\n  </div>\n</section>\n\n')

opts_area = ''.join('<option>%s</option>' % a[0] for a in AREAS) + '<option>Ainda não sei</option>'
opts_ag = ''.join('<optgroup label="%s">%s</optgroup>' % (a[0], ''.join('<option>%s</option>' % n for n, _ in a[4])) for a in AREAS)
LOCK = svg('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>')
SELOS = [('sliders', 'Sob medida'), ('layers', 'Integrado aos seus sistemas'), ('shield', 'Ecossistema seu')]
form = r'''<!-- S11 · Diagnóstico gratuito (CTA final com selos e o formulário de proposta) -->
<section class="sec fim" id="proposta" aria-labelledby="pdT">
  <div class="wrap">
    <div class="cab rv"><div class="selos">''' + ''.join('<span>%s%s</span>' % (svg(I[k]), t) for k, t in SELOS) + r'''</div><h2 class="h1" id="pdT">Vamos construir um agente <span class="tone">para o seu negócio?</span></h2><p class="lead">Seja qual for o desafio, de operação, vendas, atendimento ou decisão, a Rumo desenvolve uma solução de IA sob medida.</p></div>
    <div class="panel cd lit" id="panel">
      <!-- ENVIO POR E-MAIL (P12 do guia): sem servidor no GitHub Pages; o envio abre o e-mail do visitante com o pedido pronto, endereçado a DESTINO (no script). -->
      <form class="form" id="form" novalidate>
        <div class="f"><label for="fArea">Área</label><select id="fArea" name="area"><option value="">Escolha uma área</option>''' + opts_area + r'''</select></div>
        <div class="f" id="fAgBox"><label for="fAg">Agente de interesse <span class="trava" aria-hidden="true">''' + LOCK + r'''</span></label><select id="fAg" name="agente" aria-describedby="hAg"><option value="">Escolha um agente</option>''' + opts_ag + r'''<option>Outro ou mais de um</option></select><span class="hint" id="hAg" hidden>O agente fica para a conversa com o especialista.</span></div>
        <div class="f"><label for="fNome">Nome</label><input id="fNome" name="nome" autocomplete="name" required aria-describedby="eNome"><span class="err" id="eNome" hidden></span></div>
        <div class="f"><label for="fEmp">Empresa</label><input id="fEmp" name="empresa" autocomplete="organization" required aria-describedby="eEmp"><span class="err" id="eEmp" hidden></span></div>
        <div class="f"><label for="fEmail">E-mail corporativo</label><input id="fEmail" name="email" type="email" autocomplete="email" required aria-describedby="eEmail"><span class="err" id="eEmail" hidden></span></div>
        <div class="f"><label for="fTel">Telefone</label><input id="fTel" name="telefone" type="tel" autocomplete="tel"></div>
        <div class="f full"><label for="fMsg">Desafio</label><textarea id="fMsg" name="mensagem" rows="5" placeholder="Conte qual processo você quer automatizar ou o que o seu time precisa"></textarea></div>
        <div class="send"><small>Seus dados servem só para responder a este pedido, conforme a LGPD.</small><button class="btn btn-primary" type="submit">Solicitar proposta ''' + SETA + r'''</button></div>
        <div class="ok" id="ok" hidden role="status"><p class="h4">Seu pedido está pronto no seu e-mail.</p><p>Abrimos o seu programa de e-mail com tudo preenchido. É só enviar, e um especialista da Rumo responde.</p></div>
      </form>
    </div>
    <p class="rv" style="text-align:center;margin-top:32px"><a class="link" href="https://rumoai.io" rel="noopener">Conheça a Rumo AI em rumoai.io ''' + SETA + r'''</a></p>
  </div>
</section>

</main>

<!--RODAPE-->

'''

# ------------------------------------------------------------------ JavaScript
js_base = entre('<script src="https://cdn.jsdelivr.net/npm/lenis', '/* ---------- modelos: o contorno neon')
js_etapas = entre('/* ---------- como funciona: etapas como abas', '/* ---------- perguntas frequentes')
js_faq = entre('/* ---------- perguntas frequentes', '/* ---------- formulário: "Ainda não sei"')
js_form_base = entre('/* ---------- formulário (envio desligado) ---------- */', "form.addEventListener('submit'")

js = r'''/* ---------- contorno neon que segue o cursor (M20) ---------- */
$$('.lum').forEach(el => {
  const pos = e => { const r = el.getBoundingClientRect(); el.style.setProperty('--mx', (e.clientX - r.left) + 'px'); el.style.setProperty('--my', (e.clientY - r.top) + 'px'); };
  el.addEventListener('pointerenter', () => el.classList.add('hov'));
  el.addEventListener('pointermove', e => { el.classList.add('luz'); pos(e); });
  el.addEventListener('pointerleave', () => el.classList.remove('luz', 'hov'));
});

/* ---------- hero: a luz de cima segue o cursor no eixo x, até 120px (spotlight, padrão 04) ---------- */
(function luz(){
  const el = $('#hxLuz'), hero = $('#hero'); if (!el || reduce || !fine) return;
  let alvo = 0, x = 0, ativo = false;
  hero.addEventListener('pointermove', e => { const r = hero.getBoundingClientRect(); alvo = Math.max(-1, Math.min(1, (e.clientX - r.left) / r.width * 2 - 1)) * 120; if (!ativo) { ativo = true; requestAnimationFrame(passo); } });
  hero.addEventListener('pointerleave', () => { alvo = 0; });
  function passo(){ x += (alvo - x) * .08; el.style.setProperty('--x', x.toFixed(1) + 'px'); if (Math.abs(alvo - x) > .3) requestAnimationFrame(passo); else ativo = false; }
})();

/* ---------- hero: esfera de partículas com "AI" no centro (padrão 05). Gira devagar, cintila e o cursor afasta as partículas, que voltam por mola ---------- */
(function esfera(){
  const cv = $('#esfera'), hero = $('#hero'); if (!cv) return;
  const ctx = cv.getContext('2d');
  const COR = ['0,172,229', '127,216,245', '191,239,255', '242,251,255'];
  let W = 0, H = 0, R = 0, cx = 0, cy = 0, pts = [], rodando = true, semente = 7, t0 = -1, formado = reduce;
  const mouse = { x: -1e4, y: -1e4 };
  const rnd = () => (semente = (semente * 16807) % 2147483647) / 2147483647;
  // cada partícula nasce espalhada em volta da esfera e chega em espiral; a esfera forma primeiro e o AI fecha por último
  const partida = tipo => { const ang = rnd() * 6.283, dist = 1.5 + rnd() * 2.6; return { fx: Math.cos(ang) * dist, fy: Math.sin(ang) * dist * .75, d: tipo ? 900 + rnd() * 700 : rnd() * 900, dur: 1300 + rnd() * 700 }; };
  const suave = k => k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
  function montar(){
    semente = 7;
    const r = cv.getBoundingClientRect(); W = r.width; H = r.height;
    const dpr = Math.min(1.5, devicePixelRatio || 1); cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const mob = W < 640;
    const tab = !mob && W < 1100;
    R = mob ? Math.min(W * .34, 128) : tab ? Math.min(W * .2, 190) : Math.min(W * .162, H * .255, 248);
    cx = W / 2; cy = (mob || tab) ? 100 + R : Math.max(R + 112, H * .35);
    pts = [];
    const N = mob ? 2000 : 4200;
    for (let i = 0; i < N; i++) {
      const y = 1 - 2 * (i + .5) / N, rr = Math.sqrt(1 - y * y), th = i * 2.399963, s = 1 + (rnd() - .5) * .1;
      pts.push(Object.assign({ t: 0, x: Math.cos(th) * rr * s, y: y * s, z: Math.sin(th) * rr * s, a: .45 + rnd() * .55, c: rnd() < .55 ? 1 : (rnd() < .5 ? 0 : 2), tw: rnd() * 6.28, ox: 0, oy: 0, vx: 0, vy: 0 }, partida(0)));
    }
    // letras: desenha "AI" num canvas fora da tela e amostra os pixels
    const fs = Math.round(R * .78), off = document.createElement('canvas'), ow = Math.round(R * 1.6), oh = Math.round(fs * 1.1);
    off.width = ow; off.height = oh;
    const o = off.getContext('2d'); o.fillStyle = '#fff'; o.textAlign = 'center'; o.textBaseline = 'middle';
    o.font = '600 ' + fs + 'px Geist, system-ui, sans-serif'; o.fillText('AI', ow / 2, oh / 2 + fs * .04);
    const dados = o.getImageData(0, 0, ow, oh).data, passo = 2;
    for (let py = 0; py < oh; py += passo) for (let px = 0; px < ow; px += passo) {
      if (dados[(py * ow + px) * 4 + 3] < 140 || rnd() < .35) continue;
      pts.push(Object.assign({ t: 1, x: (px - ow / 2 + (rnd() - .5) * passo * 1.5) / R, y: (py - oh / 2 + (rnd() - .5) * passo * 1.5) / R, z: 0, a: .7 + rnd() * .3, c: rnd() < .5 ? 3 : (rnd() < .6 ? 1 : 2), tw: rnd() * 6.28, ox: 0, oy: 0, vx: 0, vy: 0 }, partida(1)));
    }
  }
  function quadro(t){
    ctx.clearRect(0, 0, W, H);
    const rot = reduce ? .6 : t * .00011, cr = Math.cos(rot), sr = Math.sin(rot), ct = Math.cos(.32), st = Math.sin(.32);
    // brilho interno da esfera
    if (!formado && t0 < 0) t0 = t;
    if (!formado && t - t0 > 3400) formado = true;
    const forma = formado ? 1 : Math.max(0, Math.min(1, (t - t0 - 600) / 2000));
    ctx.globalAlpha = forma;
    const g = ctx.createRadialGradient(cx, cy, 0, cx, cy, R * 1.1);
    g.addColorStop(0, 'rgba(0,172,229,.32)'); g.addColorStop(.5, 'rgba(0,172,229,.12)'); g.addColorStop(1, 'rgba(0,172,229,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, R * 1.1, 0, 6.283); ctx.fill();
    ctx.globalAlpha = 1;
    ctx.globalCompositeOperation = 'lighter';
    for (const p of pts) {
      let sx, sy, prof = 1, tam;
      if (p.t === 0) {
        const x1 = p.x * cr - p.z * sr, z1 = p.x * sr + p.z * cr, y2 = p.y * ct - z1 * st, z2 = p.y * st + z1 * ct;
        prof = (z2 + 1.2) / 2.2; sx = cx + x1 * R; sy = cy + y2 * R; tam = 1 + prof * 1.6;
      } else { sx = cx + p.x * R; sy = cy + p.y * R; tam = 1.8; }
      let alfa = 1;
      if (!formado) {
        const k = Math.max(0, Math.min(1, (t - t0 - p.d) / p.dur)), e = suave(k), q = 1 - e, ang = q * 1.1, c = Math.cos(ang), s2 = Math.sin(ang);
        const ddx = (cx + p.fx * R - sx) * q, ddy = (cy + p.fy * R - sy) * q;
        sx += ddx * c - ddy * s2; sy += ddx * s2 + ddy * c; alfa = Math.min(1, k * 1.6);
      }
      if (!reduce) {
        const dx = sx + p.ox - mouse.x, dy = sy + p.oy - mouse.y, d = Math.hypot(dx, dy);
        if (d < 110 && d > .1) { const f = (1 - d / 110) * 2.2; p.vx += dx / d * f; p.vy += dy / d * f; }
        p.vx = (p.vx - p.ox * .05) * .86; p.vy = (p.vy - p.oy * .05) * .86; p.ox += p.vx; p.oy += p.vy;
      }
      const brilho = alfa * p.a * (.6 + .4 * Math.sin(t * .0022 + p.tw)) * (p.t ? 1 : (.25 + prof * .75));
      ctx.fillStyle = 'rgba(' + COR[p.c] + ',' + brilho.toFixed(3) + ')';
      ctx.fillRect(sx + p.ox - tam / 2, sy + p.oy - tam / 2, tam, tam);
      if (p.t || prof > .8) { ctx.fillStyle = 'rgba(' + COR[p.c] + ',' + (brilho * .14).toFixed(3) + ')'; ctx.fillRect(sx + p.ox - tam * 2, sy + p.oy - tam * 2, tam * 4, tam * 4); }
    }
    ctx.globalCompositeOperation = 'source-over';
  }
  const laco = t => { if (rodando) quadro(t); requestAnimationFrame(laco); };
  montar();
  addEventListener('resize', montar);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { montar(); if (reduce) quadro(0); });
  if (reduce) { quadro(0); return; }
  hero.addEventListener('pointermove', e => { const r = cv.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; });
  hero.addEventListener('pointerleave', () => { mouse.x = mouse.y = -1e4; });
  if ('IntersectionObserver' in window) new IntersectionObserver(es => { rodando = es[0].isIntersecting; }).observe(hero);
  requestAnimationFrame(laco);
})();

/* ---------- vendas: a conversa digita uma vez (M11); "Repetir" reinicia ---------- */
(function conversa(){
  const ms = $$('#msgs .msg'), rep = $('#consRep'); if (!ms.length) return;
  let fila = [];
  const limpar = () => { fila.forEach(clearTimeout); fila = []; ms.forEach(m => { m.classList.remove('on'); if (m.dataset.t) m.textContent = ''; }); };
  const tudo = () => { ms.forEach(m => { if (m.dataset.t) m.textContent = m.dataset.t; m.classList.add('on'); }); };
  const tocar = () => {
    limpar(); rep.hidden = true; let t = 300;
    ms.forEach(m => {
      const txt = m.dataset.t, cli = m.classList.contains('cli');
      fila.push(setTimeout(() => m.classList.add('on'), t));
      if (txt && !cli) {
        const car = document.createElement('i'); car.className = 'car';
        for (let k = 1; k <= txt.length; k++) fila.push(setTimeout(() => { m.textContent = txt.slice(0, k); if (k < txt.length) m.appendChild(car); }, t + 200 + k * 28));
        t += 200 + txt.length * 28 + 600;
      } else { if (txt) m.textContent = txt; t += 800; }
    });
    fila.push(setTimeout(() => { rep.hidden = false; }, t));
  };
  rep.addEventListener('click', tocar);
  if (reduce || !('IntersectionObserver' in window)) { tudo(); return; }
  const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { io.disconnect(); tocar(); } }, { threshold: .4 });
  io.observe($('#cons'));
})();

/* ---------- operações e decisão: o documento é lido e o gráfico desenha uma vez ao entrar na tela (padrão 06) ---------- */
(function exemplos(){
  const doc = $('#doc'), bi = $('#bi');
  $$('.campo', doc).forEach((c, i) => c.style.transitionDelay = (300 + i * 220) + 'ms');
  const barras = () => $$('.barra .t i', bi).forEach((b, i) => { b.style.transitionDelay = (i * 60) + 'ms'; b.style.width = b.dataset.w + '%'; });
  if (reduce || !('IntersectionObserver' in window)) { doc.classList.add('on'); barras(); return; }
  const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; io.unobserve(e.target); if (e.target === doc) doc.classList.add('on'); else barras(); }), { threshold: .45 });
  io.observe(doc); io.observe(bi);
})();

/* ---------- integração: as linhas desenham ao entrar na tela; o cursor num nó acende o caminho ---------- */
(function diagrama(){
  const d = $('#diag'); if (!d) return;
  if (reduce || !('IntersectionObserver' in window)) d.classList.add('on');
  else { const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { io.disconnect(); d.classList.add('on'); } }, { threshold: .4 }); io.observe(d); }
  $$('.nd', d).forEach(n => {
    const ln = $('.ln[data-n="' + n.dataset.n + '"]', d);
    n.addEventListener('pointerenter', () => { n.classList.add('acesa'); ln.classList.add('acesa'); });
    n.addEventListener('pointerleave', () => { n.classList.remove('acesa'); ln.classList.remove('acesa'); });
  });
})();

/* ---------- Sófi: o quadro fica fixo e a rolagem avança as três etapas; os botões levam a cada etapa ---------- */
(function sofi(){
  const tr = $('#trilho'), f = $('#fluxoS'), leg = $('#fsLeg'), bs = $$('.passos-s button'); if (!tr) return;
  const LEG = ''' + repr(LEG).replace("'", '"') + r''';
  const marcar = p => { if (f.dataset.p === String(p)) return; f.dataset.p = p; leg.textContent = LEG[p]; bs.forEach(b => b.setAttribute('aria-current', b.dataset.p === String(p) ? 'true' : 'false')); };
  const fixo = () => getComputedStyle($('.pino', tr)).position === 'sticky';
  const ler = () => { if (!fixo()) { marcar(2); return; } const r = tr.getBoundingClientRect(), total = r.height - innerHeight; const k = Math.max(0, Math.min(.999, -r.top / total)); marcar(Math.floor(k * 3)); };
  addEventListener('scroll', ler, { passive: true }); addEventListener('resize', ler); ler();
  bs.forEach(b => b.addEventListener('click', () => { const r = tr.getBoundingClientRect(), total = r.height - innerHeight; scrollTo({ top: scrollY + r.top + total * (+b.dataset.p + .5) / 3, behavior: reduce ? 'auto' : 'smooth' }); }));
})();

/* ---------- agentes: o link do card leva ao formulário com a área já marcada ---------- */
$$('.c-ag a[data-area]').forEach(a => a.addEventListener('click', () => { const ar = $('#fArea'); ar.value = a.dataset.area; ar.dispatchEvent(new Event('change')); }));

/* ---------- formulário: "Ainda não sei" na área trava o agente ---------- */
(function trava(){
  const area = $('#fArea'), ag = $('#fAg'), box = $('#fAgBox'), dica = $('#hAg');
  const aplicar = () => { const t = area.value === 'Ainda não sei'; ag.disabled = t; if (t) ag.value = ''; box.classList.toggle('travado', t); dica.hidden = !t; };
  area.addEventListener('change', aplicar); aplicar();
})();

'''

js_submit = r'''form.addEventListener('submit', e => {
  e.preventDefault();
  const ok = regras.map(([id, eid, f, msg]) => checar(id, eid, f(), msg));
  const primeiro = regras.find((r, i) => !ok[i]);
  if (primeiro) { $(primeiro[0]).focus(); return; }
  // envio pelo e-mail do visitante: monta o pedido e abre o programa de e-mail
  const DESTINO = 'comercial@rumosolucoes.com';
  const NL = String.fromCharCode(10);
  const val = id => ($(id).value || '').trim();
  const linhas = [['Área', val('#fArea')], ['Agente', $('#fAg').disabled ? 'A definir na conversa' : val('#fAg')], ['Nome', val('#fNome')], ['Empresa', val('#fEmp')], ['E-mail', val('#fEmail')], ['Telefone', val('#fTel')]]
    .filter(([, v]) => v).map(([k, v]) => k + ': ' + v);
  const msg = val('#fMsg');
  const corpo = linhas.join(NL) + (msg ? NL + NL + 'Desafio:' + NL + msg : '');
  location.href = 'mailto:' + DESTINO + '?subject=' + encodeURIComponent('Proposta de IA · ' + val('#fEmp')) + '&body=' + encodeURIComponent(corpo);
  [...form.children].forEach(c => { if (c.id !== 'ok') c.hidden = true; });
  $('#ok').hidden = false;
});
})();
</script>
</body></html>
'''

# ================== v5: menos blocos, menos texto, mais hierarquia ==================
css += r"""
/* v5: hierarquia mais clara, menos texto por bloco */
.c-ag{padding:64px;min-height:560px}
.c-ag .tx{gap:24px}
.c-ag .tx .h2{max-width:460px}
.chips-ag{display:flex;flex-wrap:wrap;gap:8px;margin-top:4px}
.chips-ag span{height:36px;padding:0 16px;display:inline-flex;align-items:center;border-radius:var(--radius-pill);box-shadow:inset 0 0 0 1px var(--border);font-size:var(--text-small);color:var(--fg-muted)}
.palco{min-height:440px}
.difs3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;max-width:920px;margin:48px auto 0}
.difs3 div{display:flex;align-items:center;gap:14px;font-weight:500}
.difs3 .cir{width:44px;height:44px;border-radius:50%;flex:none;display:grid;place-items:center;background:radial-gradient(circle at 30% 25%,var(--color-ink-800),var(--color-ink-950) 70%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14);color:var(--brand)}
.difs3 .cir .ico{width:18px;height:18px}
.prova{align-items:center}
.prova .l{grid-column:1/6;display:flex;flex-direction:column;align-items:flex-start;gap:20px}
.prova .l p{color:var(--fg-muted)}
.prova .fluxo-s{grid-column:7/13}
.passos4{list-style:none;margin:0 auto 40px;padding:0;max-width:880px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.passos4 li{display:flex;flex-direction:column;gap:10px;padding-top:16px;border-top:1px solid var(--border);font-size:var(--text-small);font-weight:500}
.passos4 li:first-child{border-top-color:var(--brand)}
.passos4 .n{font-family:var(--font-mono);font-size:var(--text-label);font-weight:400;color:var(--brand-text)}
.diag{max-width:720px;padding:32px}
.prova .fs-meio{opacity:1}
.prova .fs-meio .cir{background:var(--brand);color:var(--on-brand);box-shadow:0 0 0 8px rgba(0,172,229,.1),0 0 40px -6px rgba(0,172,229,.7)}
.prova .fs-seta{color:var(--brand)}
@media (max-width:1100px) and (min-width:641px){.hx{min-height:0;padding-top:520px}}
@media (max-width:960px){.c-ag{padding:28px;min-height:0}.difs3{grid-template-columns:1fr;max-width:420px}.prova .l,.prova .fluxo-s{grid-column:1/-1}.prova .fluxo-s{margin-top:40px}.passos4{grid-template-columns:1fr 1fr}}
"""

cards = ''
for k, (area, t1, t2, txt, ags) in enumerate(AREAS):
    cards += ('      <article class="c-ag cd lum g12%s rv" aria-labelledby="agA%d">\n' % (' inv' if k == 1 else '', k)
              + '        <div class="tx"><span class="micro-l">%02d · %s</span><h3 class="h2" id="agA%d">%s <span class="tone">%s</span></h3>' % (k + 1, area, k, t1, t2)
              + '<div class="chips-ag">' + ''.join('<span>%s</span>' % n for n, _ in ags) + '</div>'
              + '<a class="link" href="#proposta" data-area="%s">Quero um agente de %s %s</a></div>\n' % (area, area.split(' ')[0].lower(), SETA)
              + '        <div class="vis"><div class="palco">' + VIS[k] + '</div></div>\n'
              + '      </article>\n')
agentes = r"""<!-- S04 · Serviços: os agentes, em três cards alternados por área -->
<section class="sec" id="agentes" aria-labelledby="agT">
  <div class="wrap">
    <div class="cab rv">
      <span class="micro-l">Agentes inteligentes</span>
      <h2 class="h2" id="agT">Um agente para cada área <span class="tone">da sua empresa.</span></h2>
    </div>
    <div class="cards-ag">
""" + cards + r"""    </div>
  </div>
</section>

"""

D3 = [('code', 'Especialistas em software e dados'), ('sliders', 'Treinados na sua realidade'), ('shield', 'Agente e dados ficam com você')]
integ = r"""<!-- S10 · Diferenciais: integração aos sistemas que a empresa já usa -->
<section class="sec" id="integracao" aria-labelledby="inT">
  <div class="wrap">
    <div class="cab rv">
      <span class="micro-l">Integração</span>
      <h2 class="h2" id="inT">Conecta ao que a sua empresa <span class="tone">já usa.</span></h2>
      <p class="lead">Sem trocar sistemas e sem parar a operação.</p>
    </div>
    <div class="diag cd lum rv" id="diag">""" + diag + r"""</div>
    <div class="difs3 rv">""" + ''.join('<div><span class="cir">%s</span>%s</div>' % (svg(I[k]), t) for k, t in D3) + r"""</div>
  </div>
</section>

"""

sofi = r"""<!-- S07 · Produtos: a Sófi, agente próprio em operação -->
<section class="sec" id="sofi" aria-labelledby="sfT">
  <div class="wrap">
    <div class="g12 prova">
      <div class="l rv">
        <span class="micro-l">Em operação</span>
        <h2 class="h2" id="sfT">A Sófi já atende <span class="tone">clientes e o time da Rumo.</span></h2>
        <p>Entende áudio, vídeo, print, PDF e texto e faz a triagem antes de passar a conversa para um especialista.</p>
      </div>
      <div class="fluxo-s cd lum rv" data-p="2">
        <div class="fs-col"><span class="tag">Chega</span>""" + ''.join('<span class="fs-in">%s%s</span>' % (svg(I[k]), t) for k, t in ENT) + r"""</div>
        <span class="fs-seta a1" aria-hidden="true">""" + SETA + r"""</span>
        <div class="fs-meio s1"><span class="cir">""" + svg(I['bot']) + r"""</span><b>Sófi</b><span class="tag">Triagem</span></div>
        <span class="fs-seta a2" aria-hidden="true">""" + SETA + r"""</span>
        <div class="fs-meio s2"><span class="cir">""" + svg(I['user']) + r"""</span><b>Especialista</b><span class="tag">Atende</span></div>
      </div>
    </div>
  </div>
</section>

"""

P4 = ['Diagnóstico gratuito', 'MVP do agente', 'Entrada na operação', 'Evolução contínua']
form = form.split('<div class="cab rv"><div class="selos">')[0] + (
    '<div class="cab rv"><span class="micro-l">Proposta de IA</span><h2 class="h1" id="pdT">Vamos construir um agente <span class="tone">para o seu negócio?</span></h2></div>\n'
    '    <ol class="passos4 rv" aria-label="Como funciona">' + ''.join('<li><span class="n">%02d</span>%s</li>' % (i + 1, t) for i, t in enumerate(P4)) + '</ol>\n'
    '    <div class="panel cd lit" id="panel">' + form.split('<div class="panel cd lit" id="panel">')[1])
form = form.replace('<!-- S11 · Diagnóstico gratuito (CTA final com selos e o formulário de proposta) -->', '<!-- S11 · Diagnóstico gratuito (CTA final com as etapas e o formulário de proposta) -->')
grade = como = faq = ''

saida = (head + comum + pill + marquee + css + etapas_faq_form + resp + hero + agentes + integ + grade + sofi + como + faq + form
         + js_base + js + js_etapas + js_faq + js_form_base.replace('/* ---------- formulário (envio desligado) ---------- */', '/* ---------- formulário (envio pelo e-mail do visitante) ---------- */') + js_submit)
io.open(os.path.join(aqui, 'modelo.html'), 'w', encoding='utf-8').write(saida)
print('ok', len(saida))
