import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
NL = chr(10)
BAR = chr(92)
for nome in ['montar.py', 'v8_secoes.txt']:
    p = os.path.join(aqui, nome)
    s = io.open(p, encoding='utf-8').read()
    n = 0
    for fim in ['</a></li>', '</article>']:
        ruim = fim + NL + "'" + NL
        bom = fim + BAR + 'n' + "'" + NL
        n += s.count(ruim)
        s = s.replace(ruim, bom)
    io.open(p, 'w', encoding='utf-8').write(s)
    print(nome, n)
