# Home: perguntas frequentes no modelo da Terceirização e faixa de tecnologias no desenho da página de IA.
import io, os
raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
p = os.path.join(raiz, 'index.html')
s = io.open(p, encoding='utf-8').read()

def troca(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)

def linha(inicio, nova):
    """troca a linha inteira que começa com `inicio`"""
    global s
    i = s.index('\n' + inicio) + 1
    j = s.index('\n', i)
    s = s[:i] + nova + s[j:]

# ---------- perguntas frequentes: modelo da Terceirização (título centralizado e pílulas)
linha('.faq-grid{', '.faq-grid{display:block}')
linha('.faq-head{', '.faq-head{display:flex;flex-direction:column;align-items:center;text-align:center;gap:20px;max-width:820px;margin:0 auto 48px}')
linha('.faq-list{', '.faq-list{max-width:820px;margin:0 auto;display:flex;flex-direction:column;gap:10px}')
linha('.qa-item{', '.qa-item{border-radius:var(--radius-lg);background:linear-gradient(180deg,var(--color-ink-925),var(--color-ink-950));box-shadow:inset 0 0 0 1px rgba(255,255,255,.07);transition:box-shadow var(--dur-base) var(--ease-out)}\n.qa-item.open{box-shadow:inset 0 0 0 1px rgba(127,216,245,.28),inset 0 -1px 0 rgba(242,251,255,.5)}')
s = s.replace(s[s.index('\n.qa-q{') + 1:s.index('\n', s.index('\n.qa-q{') + 1)],
              '.qa-q{width:100%;display:flex;justify-content:space-between;align-items:center;gap:20px;padding:20px 24px;background:none;border:0;text-align:left;font-size:var(--text-body);font-weight:500;color:var(--fg);cursor:pointer}', 1)
linha('.qa-q:hover{', '.qa-q:hover{color:var(--fg)}')
linha('.qa-q .pm{', '.qa-q .pm{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;flex:none;color:var(--fg-muted);transition:transform var(--dur-base) var(--ease-out),color var(--dur-fast)}')
linha('.qa-item.open .pm{', '.qa-item.open .pm{transform:rotate(45deg);color:var(--brand)}')
linha('.qa-a{', '.qa-a{display:grid;grid-template-rows:0fr;transition:grid-template-rows var(--dur-base) var(--ease-out)}')
linha('.qa-a p{', '.qa-a p{padding:0 24px 22px;color:var(--fg-muted)}')
troca('<div class="faq-head">', '<div class="faq-head" id="faqHead">')

# ---------- faixa de tecnologias: dentro do grid, bloco escuro, células de 88px com divisórias
troca('.stack .cap{text-align:center;color:var(--fg-subtle)}',
      '.stack .cap{text-align:center;color:var(--fg-subtle)}\n'
      '.stack .marquee{border-radius:var(--radius-lg);background:var(--color-ink-950);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08),0 24px 48px -24px rgba(5,5,5,.9);-webkit-mask-image:none;mask-image:none}\n'
      '.stack .marquee::before,.stack .marquee::after{content:"";position:absolute;top:0;bottom:0;width:120px;z-index:1;pointer-events:none}\n'
      '.stack .marquee::before{left:0;background:linear-gradient(90deg,var(--color-ink-950),rgba(5,5,5,0));border-radius:var(--radius-lg) 0 0 var(--radius-lg)}\n'
      '.stack .marquee::after{right:0;background:linear-gradient(270deg,var(--color-ink-950),rgba(5,5,5,0));border-radius:0 var(--radius-lg) var(--radius-lg) 0}\n'
      '.stack .track .set{gap:0;padding-right:0}\n'
      '.stack .tech{height:88px;padding:0 44px;box-shadow:inset -1px 0 0 rgba(255,255,255,.1)}')
i = s.index('<section class="stack"')
j = s.index('<div class="marquee">', i)
k = s.index('</section>', j)
fim = s.rindex('</div>', j, k)   # último </div> antes de </section> fecha o .marquee
s = s[:j] + '<div class="wrap"><div class="marquee">' + s[j + len('<div class="marquee">'):fim] + '</div></div>' + s[fim + len('</div>'):]

io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
