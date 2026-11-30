# Hero de Softwares e Aplicativos: tira o botão "Ver código", o card de commit e a legenda da faixa de stack.
# Mantém o código aparecendo por trás da foto sob o cursor.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
L = io.open(p, encoding='utf-8').read().split('\n')
fora = lambda l: (l.startswith('  <button class="rh-chip"') or l.startswith('  <div class="rh-commit"')
                  or l.startswith('.rh-chip') or l.startswith('.rh-commit') or l.startswith('.rh.tudo '))
n = sum(1 for l in L if fora(l))
s = '\n'.join(l for l in L if not fora(l))

reps = [
 ('@media (max-width:1100px){.rh-chip,.rh-commit{display:none}.rh-tx{grid-column:5/13}}', '@media (max-width:1100px){.rh-tx{grid-column:5/13}}'),
 ('/* ---------- hero: a foto revela o código sob o cursor; "Ver código" mostra tudo ---------- */', '/* ---------- hero: a foto revela o código sob o cursor ---------- */'),
 ("  const sec = $('#hero'), foto = $('#rhFoto'), cod = $('#rhCod'), chip = $('#rhChip'); if (!sec || !cod) return;\n"
  "  chip.addEventListener('click', () => { const on = !sec.classList.contains('tudo'); sec.classList.toggle('tudo', on); chip.setAttribute('aria-pressed', on ? 'true' : 'false'); });\n",
  "  const foto = $('#rhFoto'), cod = $('#rhCod'); if (!foto || !cod) return;\n"),
 ("stack = '<!-- S10b · Faixa de tecnologias: a mesma da Home -->\\n' + HOME[_a:_b] + '\\n\\n'",
  "stack = '<!-- S10b · Faixa de tecnologias: a mesma da Home, sem a legenda -->\\n' + re.sub(r'\\s*<p class=\"micro cap\">.*?</p>', '', HOME[_a:_b], count=1) + '\\n\\n'"),
 ("assert 'Stack que sustentamos' in stack", "assert 'Stack que sustentamos' not in stack and 'class=\"marquee\"' in stack"),
 ('@media (min-width:961px){.stack{z-index:2;margin-top:-140px;padding-top:0}.rh-dica{bottom:150px}}',
  '@media (min-width:961px){.stack{z-index:2;margin-top:-94px;padding-top:0}.stack .marquee{margin-top:0}.rh-dica{bottom:150px}}'),
]
for a, b in reps:
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
print('linhas removidas', n)
