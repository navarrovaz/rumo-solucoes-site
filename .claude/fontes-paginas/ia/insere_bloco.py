# Insere um arquivo de seções (ex.: v9_secoes.txt) no montar.py, logo antes da montagem da saída.
#   python insere_bloco.py v9_secoes.txt
import io, os, sys, shutil
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
bloco = io.open(os.path.join(aqui, sys.argv[1]), encoding='utf-8').read()
s = io.open(p, encoding='utf-8').read()
assert s.count('\nsaida = (') == 1
marca = bloco.splitlines()[0]
assert marca not in s, 'bloco já inserido'
shutil.copy(p, os.path.join(aqui, 'montar-antes-' + sys.argv[1].replace('_secoes.txt', '') + '.py'))
s = s.replace('\nsaida = (', '\n' + bloco + '\nsaida = (')
io.open(p, 'w', encoding='utf-8').write(s)
print('inserido', sys.argv[1])
