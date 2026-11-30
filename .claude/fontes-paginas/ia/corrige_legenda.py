import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
A = '.nums3 span:last-child{color:var(--fg-muted);font-size:var(--text-small)}'
B = '.nums3 div > span:last-child{color:var(--fg-muted);font-size:var(--text-small)}'
for nome in ['montar.py', 'v8_secoes.txt']:
    p = os.path.join(aqui, nome)
    s = io.open(p, encoding='utf-8').read()
    assert s.count(A) == 1, nome
    s = s.replace(A, B)
    io.open(p, 'w', encoding='utf-8').write(s)
    print(nome, 'ok')
