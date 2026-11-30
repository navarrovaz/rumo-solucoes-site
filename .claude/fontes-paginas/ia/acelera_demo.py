# Demonstração da página de IA mais rápida: conversa e CRM com cerca de metade do tempo.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
for nome in ['montar.py', 'v24_whatsapp.txt']:
    p = os.path.join(aqui, nome)
    s = io.open(p, encoding='utf-8').read()
    def troca(a, b):
        global s
        assert s.count(a) == 1, (nome, a[:60])
        s = s.replace(a, b)
    # WhatsApp: cliente digita mais rápido, agente escreve mais rápido, menos pausa entre mensagens
    troca("await espera(700); st.textContent = 'digitando…'", "await espera(300); st.textContent = 'digitando…'")
    troca('await espera(900 + x.length * 18);', 'await espera(450 + x.length * 7);')
    troca('balao(q, x, h); previa(k, x); await espera(900);', 'balao(q, x, h); previa(k, x); await espera(400);')
    troca('for (let j = 1; j <= x.length; j++) { sp.textContent = x.slice(0, j); await espera(22); }\n          await espera(350);',
          'for (let j = 2; j <= x.length + 1; j += 2) { sp.textContent = x.slice(0, j); await espera(15); }\n          await espera(150);')
    troca('} else await espera(900);', '} else await espera(500);')
    troca('await espera(700); b.classList.add(\'lido\'); await espera(500);', 'await espera(350); b.classList.add(\'lido\'); await espera(250);')
    troca("lis[k].classList.add('nova'); await espera(1100);", "lis[k].classList.add('nova'); await espera(600);")
    # CRM: cursor mais curto, digitação mais rápida
    troca("cur.style.transform = 'translate(' + x + 'px,' + y + 'px)'; await espera(800);", "cur.style.transform = 'translate(' + x + 'px,' + y + 'px)'; await espera(450);")
    troca('.ia-cur{position:absolute;left:0;top:0;display:flex;align-items:flex-start;gap:4px;pointer-events:none;opacity:0;z-index:6;transition:transform var(--dur-slow) var(--ease-out)',
          '.ia-cur{position:absolute;left:0;top:0;display:flex;align-items:flex-start;gap:4px;pointer-events:none;opacity:0;z-index:6;transition:transform var(--dur-base) var(--ease-out)')
    troca('.rd-card{position:relative;display:flex;flex-direction:column;gap:6px;padding:10px;border-radius:var(--radius-sm);background:var(--rd-superficie);box-shadow:0 1px 2px rgba(33,36,41,.12);transition:transform var(--dur-slow)',
          '.rd-card{position:relative;display:flex;flex-direction:column;gap:6px;padding:10px;border-radius:var(--radius-sm);background:var(--rd-superficie);box-shadow:0 1px 2px rgba(33,36,41,.12);transition:transform var(--dur-base)')
    troca('await espera(900); cur.classList.add(\'on\'); await espera(300);', 'await espera(500); cur.classList.add(\'on\'); await espera(200);')
    troca('gav.classList.add(\'on\'); await espera(500);', 'gav.classList.add(\'on\'); await espera(350);')
    troca('for (let j = 1; j <= t.length; j++) { f.textContent = t.slice(0, j); await espera(26); }\n      await espera(200);',
          'for (let j = 2; j <= t.length + 1; j += 2) { f.textContent = t.slice(0, j); await espera(15); }\n      await espera(100);')
    troca('dest0.prepend(card); somar(); await espera(1000);', 'dest0.prepend(card); somar(); await espera(600);')
    troca("card.classList.add('pega'); await espera(250);", "card.classList.add('pega'); await espera(150);")
    troca('somar(); await espera(600);\n    const tf', 'somar(); await espera(350);\n    const tf')
    troca("toast.classList.add('on'); await espera(2600);", "toast.classList.add('on'); await espera(1800);")
    troca("cur.classList.remove('on'); await espera(900);", "cur.classList.remove('on'); await espera(500);")
    # laço: menos espera entre as telas e entre as conversas
    troca("mostrar('wa'); await conversa(0); await espera(1600);", "mostrar('wa'); await conversa(0); await espera(900);")
    troca("mostrar('wa'); await espera(900);", "mostrar('wa'); await espera(500);")
    troca('await avisar(k); await conversa(k); await espera(2400);', 'await avisar(k); await conversa(k); await espera(1400);')
    io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
