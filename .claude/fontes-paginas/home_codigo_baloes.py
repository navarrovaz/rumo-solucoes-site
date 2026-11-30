# Home (2026-11-30, pedido do usuário, versão local):
# 1) no subtítulo do hero, os serviços ficam em fonte de código (Geist Mono), cada um numa cor, com opacidade um pouco menor:
#    terceirização de profissionais (ciano), desenvolvimento de software (violeta), aplicativos (rosa),
#    soluções com IA (verde) e suporte de infraestrutura (âmbar);
# 2) a rede animada do fundo fica mais rápida e, quando um pulso chega a um hub, aparece um balão curto com um serviço
#    da Rumo, na cor do serviço; o balão dura um pouco mais que o pulso. Não cobre o texto do hero nem os HUDs.
# Guia: amplia a exceção E48 (v0.8.13).
import io, os, re
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
H = os.path.join(raiz, 'index.html')
s = io.open(H, encoding='utf-8', newline='').read()
assert 'sv-ter' not in s, 'já aplicado'

def troca(a, b):
    global s
    for v in (a, a.replace('\n', '\r\n')):
        if s.count(v) == 1:
            s = s.replace(v, b if v == a else b.replace('\n', '\r\n')); return
    raise AssertionError((a[:90], s.count(a)))

# ---------------------------------------------------------------- 1) subtítulo
troca('<p class="lead rv-h">Você diz o que precisa, e a Rumo entrega: <span class="grifo">terceirização de profissionais</span>, <span class="grifo">desenvolvimento de software e aplicativos</span>, <span class="grifo">soluções com IA</span> e <span class="grifo">suporte de infraestrutura</span>, com a equipe no tamanho que você quiser.</p>',
      '<p class="lead rv-h">Você diz o que precisa, e a Rumo entrega: <span class="cod sv-ter">terceirização de profissionais</span>, <span class="cod sv-dev">desenvolvimento de software</span> e <span class="cod sv-app">aplicativos</span>, <span class="cod sv-ia">soluções com IA</span> e <span class="cod sv-sup">suporte de infraestrutura</span>, com a equipe no tamanho que você quiser.</p>')
troca('.hero .lead .grifo{color:var(--brand-text)}',
      '/* serviços em fonte de código, cada um numa cor, com opacidade um pouco menor (2026-11-30) */\n'
      '.sv-ter{--sv:var(--brand-text)}.sv-dev{--sv:var(--color-neon-violet)}.sv-app{--sv:var(--dm-rose)}.sv-ia{--sv:var(--color-neon-green)}.sv-sup{--sv:var(--dm-amber)}\n'
      '.hero .lead .cod{font-family:var(--font-mono);font-size:.88em;letter-spacing:-0.01em;color:var(--sv);opacity:.82;white-space:nowrap}')

# ---------------------------------------------------------------- 2) balões da rede
troca('  <div class="hub-card" id="hubCard"></div>', '  <div class="hero-pings" id="heroPings" aria-hidden="true"></div>\n  <div class="hub-card" id="hubCard"></div>')
css = '''
/* ---------- hero: balões curtos de serviço quando um pulso da rede chega a um hub (2026-11-30) ---------- */
.hero-pings{position:absolute;inset:0;z-index:2;pointer-events:none}
.ping{position:absolute;display:flex;flex-direction:column;gap:3px;padding:8px 12px;border-radius:var(--radius-md);background:var(--color-ink-900);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12),0 12px 32px -12px rgba(5,5,5,.9);white-space:nowrap;opacity:0;transform:translateY(6px) scale(.96);transition:opacity var(--dur-fast) var(--ease-out),transform var(--dur-base) var(--ease-out)}
.ping.on{opacity:1;transform:none}
.ping b{display:flex;align-items:center;gap:6px;font-family:var(--font-mono);font-size:var(--text-mono-micro);font-weight:500;letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--sv)}
.ping b::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--sv);box-shadow:0 0 8px var(--sv)}
.ping span{font-size:var(--text-caption);color:var(--fg)}
@media (max-width:960px){.hero-pings{display:none}}
'''
troca('</style></head>', css + '</style></head>')

# rede mais rápida
troca('let x = n.x + Math.sin(t*.00035 + n.ph) * n.amp * .6, y = n.y + Math.cos(t*.00028 + n.ph) * n.amp * .6;',
      'let x = n.x + Math.sin(t*.0007 + n.ph) * n.amp * .6, y = n.y + Math.cos(t*.00056 + n.ph) * n.amp * .6;')
troca('if (t - last > 650){ last = t; const e = edges.filter(x=>x[2]===2); const pick = e[Math.floor(Math.random()*e.length)]; pulses.push({ e: Math.random()<.5 ? pick : [pick[1],pick[0],2], t0: t, dur: 1600 + Math.random()*900 }); }',
      'if (t - last > 380){ last = t; const e = edges.filter(x=>x[2]===2); const pick = e[Math.floor(Math.random()*e.length)]; pulses.push({ e: Math.random()<.5 ? pick : [pick[1],pick[0],2], t0: t, dur: 900 + Math.random()*600 }); }')
troca('      pulses = pulses.filter(p => t - p.t0 < p.dur);',
      '      pulses = pulses.filter(p => { const vivo = t - p.t0 < p.dur; if (!vivo) aviso(p.e[1], P, t); return vivo; });')

# balões: um por chegada, no máximo 3 na tela, nunca sobre o texto do hero nem sobre os HUDs
js = r'''
  /* balões de serviço: quando um pulso chega a um hub, um aviso curto na cor do serviço; dura um pouco mais que o pulso */
  const pings = $('#heroPings');
  const AVISOS = {
    squad: [['sv-ter', 'Terceirização', 'Profissional alocado no squad'], ['sv-ter', 'Terceirização', 'Equipe ampliada sob demanda']],
    sistema: [['sv-dev', 'Desenvolvimento', 'Nova versão do sistema publicada'], ['sv-app', 'Aplicativos', 'Atualização do app publicada']],
    'sustentação': [['sv-sup', 'Suporte', 'Monitoramento 24/7 ativo'], ['sv-sup', 'Suporte', 'Chamado resolvido pelo time']],
    ia: [['sv-ia', 'Soluções com IA', 'Agente de IA atendeu um cliente'], ['sv-ia', 'Soluções com IA', 'Integração com IA concluída']],
    nuvem: [['sv-sup', 'Suporte', 'Ambiente em nuvem atualizado']],
    dados: [['sv-dev', 'Desenvolvimento', 'Painel de dados atualizado']]
  };
  let ultimoAviso = 0, vivos = 0;
  const cruza = (a, b) => a.left < b.right && a.right > b.left && a.top < b.bottom && a.bottom > b.top;
  function aviso(i, P, t){
    if (!pings || reduce || i >= HUBS.length || vivos >= 3 || t - ultimoAviso < 700) return;
    const lista = AVISOS[(nodes[i].meta || '').split(' · ')[0]]; if (!lista) return;
    const [cls, servico, texto] = lista[Math.floor(Math.random() * lista.length)];
    const el = document.createElement('div'); el.className = 'ping ' + cls;
    el.innerHTML = '<b>' + servico + '</b><span>' + texto + '</span>';
    const [x, y] = P[i]; el.style.left = Math.round(x + 16) + 'px'; el.style.top = Math.round(y - 58) + 'px';
    pings.appendChild(el);
    const r = el.getBoundingClientRect(), hr = hero.getBoundingClientRect();
    if (r.right > hr.right - 12) { el.style.left = Math.round(x - 16 - r.width) + 'px'; }
    const r2 = el.getBoundingClientRect();
    const livres = ['.hero-content', '.hud-meta', '.hud-clock', '.hud-scroll'].every(sel => { const o = $(sel); return !o || !cruza(r2, o.getBoundingClientRect()); });
    if (!livres || r2.top < hr.top + 70 || r2.bottom > hr.bottom - 8) { el.remove(); return; }
    ultimoAviso = t; vivos++;
    requestAnimationFrame(() => el.classList.add('on'));
    setTimeout(() => { el.classList.remove('on'); setTimeout(() => { el.remove(); vivos--; }, 260); }, 2300);
  }
'''
troca("  function pos(n, t){", js + "  function pos(n, t){")
io.open(H, 'w', encoding='utf-8', newline='').write(s)

# ---------------------------------------------------------------- guia: amplia a exceção E48
GP = os.path.join(raiz, 'design-system', 'design-system-site.md'); t = io.open(GP, encoding='utf-8', newline='').read()
for a, b in [
  (' **Exceção [v0.8.13]:** no hero da Home, a 1ª frase do título e, no subtítulo, os quatro serviços (terceirização, desenvolvimento, soluções com IA e suporte) ficam em `brand-text`, por pedido do usuário (E48).',
   ' **Exceção [v0.8.13]:** no hero da Home, a 1ª frase do título fica em `brand-text`; no subtítulo, os serviços ficam em Geist Mono, cada um numa cor a 82% (terceirização em `brand-text`, desenvolvimento de software em `neon-violet`, aplicativos em `dm-rose`, soluções com IA em `neon-green`, suporte de infraestrutura em `dm-amber`), e a rede do fundo mostra balões curtos de serviço nas mesmas cores, por pedido do usuário (E48).'),
  ('; no subtítulo, os quatro serviços em `brand-text` ("Você diz o que precisa, e a Rumo entrega: ...") |',
   '; no subtítulo, os serviços em Geist Mono, cada um numa cor a 82% (ciano, violeta, rosa, verde e âmbar); rede do fundo mais rápida, com balões de serviço nas mesmas cores quando um pulso chega a um hub |'),
]:
    assert t.count(a) == 1, (a[:70], t.count(a)); t = t.replace(a, b)
io.open(GP, 'w', encoding='utf-8', newline='').write(t)
print('ok')
