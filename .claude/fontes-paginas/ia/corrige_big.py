import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
REGRA = '.big{font-size:var(--text-stat);font-weight:var(--text-stat--font-weight);letter-spacing:var(--text-stat--letter-spacing);line-height:var(--text-stat--line-height)}\n'
ALVO = '/* ---------- v8 · blocagem editorial ---------- */\n'
for nome in ['montar.py', 'v8_secoes.txt']:
    p = os.path.join(aqui, nome)
    s = io.open(p, encoding='utf-8').read()
    assert s.count(ALVO) == 1, nome
    if REGRA not in s:
        s = s.replace(ALVO, ALVO + REGRA)
    io.open(p, 'w', encoding='utf-8').write(s)
    print(nome, 'ok')
