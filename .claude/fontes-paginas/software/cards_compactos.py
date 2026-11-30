# Cards de plataforma no hero mais baixos e com fontes menores, subordinados ao título do hero (2026-11-29):
# ícone e nome na mesma linha, subtítulo e texto curtos embaixo; o card fica mais largo que alto.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'cards_compactos' not in s, 'já aplicado'

# ícone e nome passam a dividir a primeira linha
a = "'<article class=\"tp rv\" tabindex=\"0\"><span class=\"giro\" aria-hidden=\"true\"></span><span class=\"ict\">%s</span><b class=\"tp-n\">%s</b><h3 class=\"tp-t\">%s</h3><p>%s</p></article>'"
assert s.count(a) == 1, 'markup do card'
s = s.replace(a, "'<article class=\"tp rv\" tabindex=\"0\"><span class=\"giro\" aria-hidden=\"true\"></span><div class=\"tp-h\"><span class=\"ict p\">%s</span><b class=\"tp-n\">%s</b></div><h3 class=\"tp-t\">%s</h3><p>%s</p></article>'")

css = r'''
/* cards_compactos (2026-11-29): hierarquia abaixo do título do hero (48px): nome 20px, subtítulo 15px, texto 13px */
.rh .rh-tp{margin-top:48px}
.tp-g{gap:16px}
.tp{padding:22px 24px;border-radius:var(--radius-lg)}
.tp-h{display:flex;align-items:center;gap:12px}
.tp .ict{margin-bottom:0}
.tp-n{font-size:var(--text-h4);line-height:var(--text-h4--line-height);letter-spacing:var(--text-h4--letter-spacing)}
.tp-t{margin:16px 0 0;min-height:0;font-size:var(--text-button);line-height:var(--text-small--line-height);letter-spacing:0;font-weight:500;color:var(--fg)}
.tp p{margin-top:6px;font-size:var(--text-caption);line-height:var(--text-caption--line-height)}
.tp:hover,.tp:focus-visible{transform:translateY(-3px)}
'''
b = "T = troca(T, '</style></head>', css + '</style></head>')"
assert s.count(b) == 1
s = s.replace(b, "css += r'''" + css + "'''\n" + b)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
