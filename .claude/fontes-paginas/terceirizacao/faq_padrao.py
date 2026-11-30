# Terceirização: perguntas frequentes no padrão do site (o da página de IA): cabeçalho à esquerda com link à direita
# e lista de ponta a ponta do grid, com fios, "+" em círculo e todas fechadas.
import io, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modelo.html')
s = io.open(p, encoding='utf-8').read()
def troca(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

troca('/* ---------- S11 · CTA final com o formulário ---------- */',
      '/* perguntas frequentes no padrão do site: cabeçalho à esquerda, lista de ponta a ponta com fios */\n'
      '.cab-e{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:end;column-gap:24px;row-gap:12px;margin-bottom:48px}\n'
      '.cab-e .h2{grid-column:1;max-width:760px}\n'
      '.cab-e p{grid-column:1;color:var(--fg-muted)}\n'
      '.cab-e .link{grid-column:2;grid-row:1/3;align-self:end;white-space:nowrap}\n'
      '#faq .faq{max-width:none;gap:0;border-bottom:1px solid var(--border)}\n'
      '#faq .qa,#faq .qa.open{border-radius:0;background:none;box-shadow:none;border-top:1px solid var(--border)}\n'
      '#faq .qa-q{padding:24px 0}\n'
      '#faq .qa-q .pm{box-shadow:inset 0 0 0 1px var(--border-strong)}\n'
      '#faq .qa-a p{padding:0 0 24px;max-width:760px}\n\n'
      '/* ---------- S11 · CTA final com o formulário ---------- */')
troca('  .pc-t,.pc-v,.cf-t,.cf-v{grid-column:1/-1}', '  .cab-e{grid-template-columns:1fr}.cab-e .link{grid-column:1;grid-row:auto}\n  .pc-t,.pc-v,.cf-t,.cf-v{grid-column:1/-1}')
SETA = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
troca('<div class="cab rv"><span class="micro-l">Perguntas frequentes</span><h2 class="h2" id="fqT">Perguntas, <span class="tone">respondidas.</span></h2></div>',
      '<div class="cab-e rv"><h2 class="h2" id="fqT">Perguntas frequentes</h2><p>Não achou a sua? Escreva para o time e um especialista responde.</p><a class="link" href="mailto:comercial@rumosolucoes.com">comercial@rumosolucoes.com ' + SETA + '</a></div>')
troca('<div class="qa open"><h3><button class="qa-q" type="button" aria-expanded="true" aria-controls="a0">',
      '<div class="qa"><h3><button class="qa-q" type="button" aria-expanded="false" aria-controls="a0">')
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
