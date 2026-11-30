import io, sys
p = sys.argv[1]; s = io.open(p, encoding='utf-8').read()
def troca(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

# 1. hero: colunas alinhadas pelo topo
troca(".hx-txt{align-items:end;row-gap:32px}", ".hx-txt{align-items:start;row-gap:32px}")
troca(".hx-dir{grid-column:9/13;display:flex;flex-direction:column;align-items:flex-start;gap:24px;padding-bottom:10px}",
      ".hx-dir{grid-column:9/13;display:flex;flex-direction:column;align-items:flex-start;gap:24px}")

# 3. esfera no tablet: menor e no topo, com o texto descendo
troca("R = mob ? Math.min(W * .34, 128) : Math.min(W * .162, H * .255, 248);",
      "const tab = !mob && W < 1100;\n    R = mob ? Math.min(W * .34, 128) : tab ? Math.min(W * .2, 190) : Math.min(W * .162, H * .255, 248);")
troca("cx = W / 2; cy = mob ? 100 + R : Math.max(R + 112, H * .35);", "cx = W / 2; cy = (mob || tab) ? 100 + R : Math.max(R + 112, H * .35);")

# 2. seções enxutas: redefine o conteúdo logo antes de montar a saída
novo = open(__file__.replace('patch_v5.py', 'v5_secoes.txt'), encoding='utf-8').read()
troca("\nsaida = (", "\n" + novo + "\nsaida = (")
io.open(p, 'w', encoding='utf-8').write(s); print('ok')
