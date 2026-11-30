# Home, cards de serviços da S19 (2026-11-30, pedido do usuário, versão local), na lógica dos cards de "Áreas de atuação" da página de IA:
# - "Uma parceira para a operação inteira." em azul;
# - borda com a luz girando (giro, 3,6 s por volta), em revezamento de um card para o outro, cada serviço com a sua cor
#   (as mesmas dos balões do hero): outsourcing ciano, software violeta, IA verde, infraestrutura âmbar, aplicativos rosa;
# - ícone no padrão da IA: disco de 56 px com aro, ícone na cor do serviço; preenche na cor no hover e quando o card vira;
# - no verso, "Falar com um especialista" vira "Contatar" e o "Voltar" fica na mesma altura do botão (52 px), na mesma linha.
import io, os, re
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
H = os.path.join(raiz, 'index.html')
s = io.open(H, encoding='utf-8', newline='').read()
assert 'vb-giro' not in s, 'já aplicado'

def troca(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)

# título da seção
troca('<h3 class="h2">Cinco frentes.<br><span class="tone">Uma parceira para a operação inteira.</span></h3>',
      '<h3 class="h2">Cinco frentes.<br><span class="tone azul">Uma parceira para a operação inteira.</span></h3>')

# giro nas duas faces e ícone no padrão da IA (a classe vb-badge sai, entra ict)
troca('<div class="vb-face vb-front">', '<div class="vb-face vb-front"><span class="vb-giro" aria-hidden="true"></span>', 5)
s = re.sub(r'(<div class="vb-face vb-back" id="vbb-[a-z]+">)', r'\1<span class="vb-giro" aria-hidden="true"></span>', s)
assert s.count('<span class="vb-giro"') == 10
troca('<span class="vb-badge" aria-hidden="true">', '<span class="vb-badge ict" aria-hidden="true">', 10)

# verso: Contatar
troca('<a class="btn btn-primary lg" href="contato/">Falar com um especialista <svg', '<a class="btn btn-primary lg" href="contato/">Contatar <svg', 3)

css = r'''
/* ---------- S19, cards de serviços na lógica de "Áreas de atuação" da página de IA (2026-11-30) ---------- */
.vb-fhd .h2 .tone.azul{color:var(--brand-text)}
/* luz girando pela borda, em revezamento: um card por vez, cada serviço com a sua cor */
.vb-giro{position:absolute;inset:0;z-index:3;border-radius:inherit;overflow:hidden;pointer-events:none;padding:1px;opacity:0;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:vbrevez calc(var(--dur-cinematic) * 15) linear infinite}
.vb-giro::before{content:"";position:absolute;left:50%;top:50%;width:160%;aspect-ratio:1;transform:translate(-50%,-50%);background:conic-gradient(from 0deg,rgba(0,172,229,0) 0deg,rgba(0,172,229,0) 200deg,var(--color-rumo-600) 260deg,var(--color-light-near) 320deg,var(--color-light-core) 345deg,rgba(0,172,229,0) 360deg);animation:volta calc(var(--dur-cinematic) * 3) linear infinite}
@keyframes volta{to{transform:translate(-50%,-50%) rotate(360deg)}}
@keyframes vbrevez{0%{opacity:0}2%{opacity:1}18%{opacity:1}20%{opacity:0}100%{opacity:0}}
#software .vb-giro{animation-delay:calc(var(--dur-cinematic) * 3)}
#ia .vb-giro{animation-delay:calc(var(--dur-cinematic) * 6)}
#infraestrutura .vb-giro{animation-delay:calc(var(--dur-cinematic) * 9)}
#aplicativos .vb-giro{animation-delay:calc(var(--dur-cinematic) * 12)}
#software .vb-giro::before{background:conic-gradient(from 0deg,rgba(155,140,255,0) 0deg,rgba(155,140,255,0) 200deg,rgba(155,140,255,.45) 260deg,var(--color-neon-violet) 320deg,var(--color-light-core) 345deg,rgba(155,140,255,0) 360deg)}
#ia .vb-giro::before{background:conic-gradient(from 0deg,rgba(61,220,151,0) 0deg,rgba(61,220,151,0) 200deg,rgba(61,220,151,.45) 260deg,var(--color-neon-green) 320deg,var(--color-light-core) 345deg,rgba(61,220,151,0) 360deg)}
#infraestrutura .vb-giro::before{background:conic-gradient(from 0deg,rgba(245,158,11,0) 0deg,rgba(245,158,11,0) 200deg,rgba(245,158,11,.45) 260deg,var(--dm-amber) 320deg,var(--color-light-core) 345deg,rgba(245,158,11,0) 360deg)}
#aplicativos .vb-giro::before{background:conic-gradient(from 0deg,rgba(225,29,72,0) 0deg,rgba(225,29,72,0) 200deg,rgba(225,29,72,.45) 260deg,var(--dm-rose) 320deg,var(--color-light-core) 345deg,rgba(225,29,72,0) 360deg)}
/* ícone no padrão das áreas da IA: disco com aro e ícone na cor do serviço; preenche no hover e com o card virado */
.vb-badge.ict{top:24px;left:24px;width:56px;height:56px;border-radius:50%;background:radial-gradient(circle at 30% 25%,var(--color-ink-800),var(--color-ink-950) 70%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.14);color:var(--brand);transition:background-color var(--dur-fast) var(--ease-out),color var(--dur-fast) var(--ease-out),box-shadow var(--dur-fast) var(--ease-out)}
.vb-badge.ict .ico{width:22px;height:22px}
#software .vb-badge.ict{color:var(--color-neon-violet)}
#ia .vb-badge.ict{color:var(--color-neon-green)}
#infraestrutura .vb-badge.ict{color:var(--dm-amber)}
#aplicativos .vb-badge.ict{color:var(--dm-rose)}
.vb-card:hover .vb-badge.ict,.vb-card.virado .vb-badge.ict{background:var(--brand);color:var(--on-brand);box-shadow:0 0 0 6px rgba(0,172,229,.12),0 0 28px -6px rgba(0,172,229,.7)}
#software:hover .vb-badge.ict,#software.virado .vb-badge.ict{background:var(--color-neon-violet);box-shadow:0 0 0 6px rgba(155,140,255,.12),0 0 28px -6px rgba(155,140,255,.7)}
#ia:hover .vb-badge.ict,#ia.virado .vb-badge.ict{background:var(--color-neon-green);box-shadow:0 0 0 6px rgba(61,220,151,.12),0 0 28px -6px rgba(61,220,151,.7)}
#infraestrutura:hover .vb-badge.ict,#infraestrutura.virado .vb-badge.ict{background:var(--dm-amber);box-shadow:0 0 0 6px rgba(245,158,11,.12),0 0 28px -6px rgba(245,158,11,.7)}
#aplicativos:hover .vb-badge.ict,#aplicativos.virado .vb-badge.ict{background:var(--dm-rose);box-shadow:0 0 0 6px rgba(225,29,72,.12),0 0 28px -6px rgba(225,29,72,.7)}
.vb-back{padding-top:100px}
/* verso: Contatar e Voltar na mesma linha e na mesma altura */
.vb-back-ft{flex-wrap:nowrap}
.vb-back-ft .vb-volta{height:52px;padding:0 22px;font-size:var(--text-button)}
@media (prefers-reduced-motion:reduce){.vb-giro{animation:none}#outsourcing .vb-giro{opacity:1}.vb-giro::before{animation:none}}
'''
troca('</style></head>', css + '</style></head>')
io.open(H, 'w', encoding='utf-8', newline='').write(s)

# guia: amplia a exceção E48 (azul no título da seção de serviços; cores por serviço nos cards)
GP = os.path.join(raiz, 'design-system', 'design-system-site.md'); t = io.open(GP, encoding='utf-8', newline='').read()
a = ' **Exceção [v0.8.13]:** no título do hero da Home, a 1ª frase ("Seu time de TI,") fica em `brand-text` e a 2ª em `fg`, por pedido do usuário (E48).'
assert t.count(a) == 1
t = t.replace(a, a[:-len(' por pedido do usuário (E48).')] + ' Na seção de serviços da S19, "Uma parceira para a operação inteira." também fica em `brand-text`, por pedido do usuário (E48).')
a = ', por pedido do usuário (E48).**' if False else '), por pedido do usuário (E48).'
i = t.index('3. **O ciano aponta.**'); j = t.index('\n', i); lin = t[i:j]
assert lin.count(a) == 1
lin = lin.replace(a, '); os cards de serviços da S19 usam as mesmas cores na luz que gira pela borda (em revezamento, um card por vez) e no ícone, por pedido do usuário (E48).')
t = t[:i] + lin + t[j:]
io.open(GP, 'w', encoding='utf-8', newline='').write(t)
print('ok')
