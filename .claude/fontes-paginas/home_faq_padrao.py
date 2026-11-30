# Home: perguntas frequentes no padrão do site (o da página de IA): cabeçalho à esquerda com link à direita,
# lista de ponta a ponta do grid com fios, "+" em círculo e todas fechadas.
import io, os, re
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
p = os.path.join(raiz, 'index.html')
s = io.open(p, encoding='utf-8').read()

def linha(inicio, nova):
    global s
    i = s.index('\n' + inicio) + 1
    j = s.index('\n', i)
    s = s[:i] + nova + s[j:]

linha('.faq-grid{', '.faq-grid{display:block}')
linha('.faq-head{', '.faq-head{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:end;column-gap:24px;row-gap:12px;margin-bottom:48px}\n'
                    '.faq-head .h2{grid-column:1;max-width:760px}\n.faq-head p{grid-column:1;color:var(--fg-muted)}\n.faq-head .link{grid-column:2;grid-row:1/3;align-self:end;white-space:nowrap}')
linha('.faq-list{', '.faq-list{border-bottom:1px solid var(--border)}')
linha('.qa-item{', '.qa-item{border-top:1px solid var(--border)}')
linha('.qa-item.open{', '')
linha('.qa-q{', '.qa-q{width:100%;display:flex;justify-content:space-between;align-items:center;gap:20px;padding:24px 0;background:none;border:0;text-align:left;font-size:var(--text-body);font-weight:500;color:var(--fg);cursor:pointer}')
linha('.qa-q .pm{', '.qa-q .pm{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;flex:none;color:var(--fg-muted);box-shadow:inset 0 0 0 1px var(--border-strong);transition:transform var(--dur-base) var(--ease-out),color var(--dur-fast)}')
linha('.qa-a p{', '.qa-a p{padding:0 0 24px;color:var(--fg-muted);max-width:760px}')
s = s.replace('\n\n.qa-q:hover', '\n.qa-q:hover', 1)

# cabeçalho igual ao da referência
i = s.index('<div class="faq-head" id="faqHead">'); j = s.index('<div class="faq-list', i)
SETA = '<svg class="ico" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
s = s[:i] + ('<div class="faq-head rv" id="faqHead">\n        <h2 class="h2" id="fq">Perguntas frequentes</h2>\n        <p>Não encontrou a sua pergunta? Fale direto com um especialista.</p>\n'
             '        <a class="link" href="contato/">Falar com um especialista ' + SETA + '</a>\n      </div>\n      ') + s[j:]
# todas fechadas
s = s.replace('<div class="qa-item open"><h3><button class="qa-q" type="button" id="q0" aria-expanded="true"', '<div class="qa-item"><h3><button class="qa-q" type="button" id="q0" aria-expanded="false"', 1)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
