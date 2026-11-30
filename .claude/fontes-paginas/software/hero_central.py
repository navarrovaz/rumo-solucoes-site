# Softwares e Aplicativos: hero na referência enviada pelo usuário (imagem 13): foto centralizada em tela cheia,
# texto e nota do Google à esquerda, card do diagnóstico, botão e três itens à direita. Mantém o código sob o cursor.
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(aqui, 'montar.py')
s = io.open(p, encoding='utf-8').read()
assert 'ch-foto' not in s, 'já aplicado'

i = s.index('hero = r"""<!-- S02 · Hero de página interna (referência wild-hours')
j = s.index('</section>\n\n"""', i) + len('</section>\n\n"""')
novo = r'''G_LOGO = '<svg class="ch-g-ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M21.35 11.1H12v2.98h5.35c-.23 1.4-1.6 4.1-5.35 4.1a6.18 6.18 0 0 1 0-12.36c1.76 0 2.94.75 3.62 1.4l2.46-2.37A9.53 9.53 0 0 0 12 2.4a9.6 9.6 0 1 0 0 19.2c5.54 0 9.2-3.9 9.2-9.37 0-.63-.07-1.1-.15-1.53z"/></svg>'
ESTRELA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2.5 2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5-4.7-4.6 6.5-.9z"/></svg>'
ITENS_H = ['Aplicativos para Android, iOS e web', 'Modernização de sistemas legados', 'Integrações com ERPs, CRMs e APIs']
hero = r"""<!-- S02 · Hero de página interna (referência do usuário): foto real centralizada em tela cheia, que revela código sob o cursor; título e nota do Google à esquerda, diagnóstico e CTA à direita -->
<section class="chero" id="hero" aria-labelledby="thT">
  <div class="ch-foto" id="rhFoto">
    <img src="../../assets/softwares/hero.webp" width="1440" height="900" alt="Desenvolvedor da Rumo diante de um notebook" fetchpriority="high">
    <pre class="rh-cod" id="rhCod" aria-hidden="true">""" + codigo.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;') + r"""</pre>
    <span class="rh-dica" aria-hidden="true">Passe o cursor sobre a foto para ver o código</span>
  </div>
  <div class="wrap ch-g">
    <div class="ch-e">
      <span class="ch-olho rv">Desenvolvimento de softwares e aplicativos</span>
      <h1 class="h1 ch-h1 rv" id="thT"><span class="ln">Seu negócio é único.</span><span class="ln ac">Sua solução também<br>deveria ser.</span></h1>
      <p class="lead rv">Desenvolvemos sistemas e aplicativos totalmente sob medida, modernizamos tecnologias legadas e integramos plataformas para impulsionar a eficiência e a evolução do seu negócio.</p>
      <div class="ch-google rv">""" + G_LOGO + r"""<span class="est" role="img" aria-label="5 de 5 estrelas">""" + ESTRELA * 5 + r"""</span><span class="nt"><b>Nota 5.0</b> no Google</span></div>
    </div>
    <div class="ch-d">
      <div class="ch-card rv"><span>Diagnóstico gratuito</span><b>Antes de qualquer contratação</b></div>
      <p class="rv">Um especialista mapeia os gargalos de arquitetura, os riscos operacionais e o tamanho ideal da equipe.</p>
      <a class="btn btn-primary lg btn-luz rv" href="#contato">Quero meu diagnóstico """ + SETA + r"""</a>
      <ul class="ch-lista rv">""" + ''.join('<li>%s</li>' % t for t in ITENS_H) + r"""</ul>
    </div>
  </div>
</section>

"""'''
s = s[:i] + novo + s[j:]

css = r'''
/* hero (referência do usuário): foto centralizada em tela cheia, texto à esquerda, diagnóstico à direita */
.chero{position:relative;min-height:max(800px,100vh);display:flex;align-items:center;padding:120px 0 72px;overflow:hidden}
.ch-foto{position:absolute;inset:0}
.ch-foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 30%}
.ch-foto::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,var(--bg) 0%,rgba(5,5,5,.7) 18%,rgba(5,5,5,0) 36%,rgba(5,5,5,0) 64%,rgba(5,5,5,.7) 82%,var(--bg) 100%),linear-gradient(180deg,rgba(5,5,5,.55) 0%,rgba(5,5,5,0) 20%,rgba(5,5,5,0) 72%,var(--bg) 100%)}
.chero .rh-dica{bottom:32px}
.ch-g{position:relative;z-index:2;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:center;width:100%;pointer-events:none}
.ch-e,.ch-d{pointer-events:auto}
.ch-e{grid-column:1/5;display:flex;flex-direction:column;align-items:flex-start;gap:22px}
.ch-olho{display:inline-flex;align-items:center;gap:10px;font-family:var(--font-mono);font-size:var(--text-label);letter-spacing:var(--text-label--letter-spacing);text-transform:uppercase;color:var(--fg-muted)}
.ch-olho::before{content:"";width:8px;height:8px;border-radius:var(--radius-xs);background:var(--brand)}
.ch-h1{font-size:var(--text-h2);line-height:var(--text-h2--line-height);letter-spacing:var(--text-h2--letter-spacing)}
.ch-h1 .ln{display:block;white-space:nowrap}
.ch-h1 .ac{color:var(--brand-text)}
.ch-e .lead{font-size:var(--text-body);color:var(--fg-muted);max-width:390px}
.ch-google{display:inline-flex;align-items:center;gap:12px;margin-top:6px;padding:10px 16px;border-radius:var(--radius-pill);background:rgba(5,5,5,.6);box-shadow:inset 0 0 0 1px var(--border-strong)}
.ch-g-ico{width:20px;height:20px;fill:var(--fg)}
.ch-google .est{display:flex;gap:2px}
.ch-google .est svg{width:13px;height:13px;fill:var(--fg)}
.ch-google .nt{font-size:var(--text-caption);color:var(--fg-muted);line-height:1.3}
.ch-google .nt b{display:block;color:var(--fg);font-weight:600}
.ch-d{grid-column:9/13;display:flex;flex-direction:column;align-items:flex-start;gap:20px}
.ch-card{display:inline-flex;flex-direction:column;gap:4px;padding:12px 16px;border-radius:var(--radius-md);background:rgba(5,5,5,.6);box-shadow:inset 0 0 0 1px rgba(0,172,229,.45)}
.ch-card span{font-family:var(--font-mono);font-size:var(--text-mono-micro);letter-spacing:var(--text-mono-micro--letter-spacing);text-transform:uppercase;color:var(--brand-text)}
.ch-card b{font-weight:500;font-size:var(--text-small)}
.ch-d > p{color:var(--fg-muted);font-size:var(--text-small)}
.ch-lista{list-style:none;margin:8px 0 0;padding:0;width:100%}
.ch-lista li{padding:14px 0;border-top:1px solid var(--border-strong);font-size:var(--text-small);color:var(--fg-muted)}
.ch-lista li:last-child{border-bottom:1px solid var(--border-strong)}
@media (max-width:1100px){.ch-e{grid-column:1/6}.ch-d{grid-column:8/13}.ch-h1 .ln{white-space:normal}}
@media (max-width:960px){
  .chero{display:block;min-height:0;padding:72px 0 48px}
  .ch-foto{position:relative;inset:auto;aspect-ratio:16/10}
  .ch-foto::after{background:linear-gradient(180deg,rgba(5,5,5,.4) 0%,rgba(5,5,5,0) 25%,rgba(5,5,5,0) 60%,var(--bg) 100%)}
  .chero .rh-cod,.chero .rh-dica{display:none}
  .ch-g{margin-top:-32px;row-gap:40px}.ch-e,.ch-d{grid-column:1/-1}
}
@media (max-width:640px){.ch-d .btn{width:100%;justify-content:center}}
'''
a = '\n/* 1b · stack que sustentamos'
assert s.count(a) == 1
s = s.replace(a, css + a)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
