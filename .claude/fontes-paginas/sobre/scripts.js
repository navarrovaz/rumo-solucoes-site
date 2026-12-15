/* ---------- Sobre a Rumo (sétima rodada, E88): só a capa vem das rodadas anteriores (E84 a E87) ---------- */
/* ---------- Sobre a Rumo (E82 a E86) ---------- */

/* capa: degradê vivo da referência Sterling (E86), escrito para a Rumo em WebGL2. Quatro camadas de turbulência
   giradas viram um valor de 0 a 1, que percorre as cores capa-* de tokens.css em OKLab. Um campo de baixa resolução
   guarda o empurrão do cursor: a velocidade do ponteiro entra num pincel gaussiano, o campo se espalha e se apaga aos
   poucos, e o desenho desloca o domínio da turbulência por ele. Com movimento reduzido, fica um quadro parado. */
(function capa(){
  const cv = $('.ab-h-cv');
  if (!cv) return;
  const gl = cv.getContext('webgl2', { antialias: false, alpha: false, premultipliedAlpha: false, preserveDrawingBuffer: false });
  if (!gl) return;
  const cs = getComputedStyle(document.documentElement);
  const cor = n => { const h = cs.getPropertyValue('--color-capa-' + n).trim().replace('#', ''); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16) / 255); };
  const cores = [cor(950), cor(700), cor(600), cor(300)].flat();

  const VS = `#version 300 es
in vec2 a; out vec2 uv;
void main(){ uv = a * .5 + .5; gl_Position = vec4(a, 0., 1.); }`;

  const FS_CAMPO = `#version 300 es
precision highp float;
in vec2 uv; out vec4 o;
uniform sampler2D uP; uniform vec2 uTx, uM, uV; uniform float uK, uA;
void main(){
  vec2 c = texture(uP, uv).xy;
  vec2 b = (texture(uP, uv + vec2(uTx.x, 0.)).xy + texture(uP, uv - vec2(uTx.x, 0.)).xy
          + texture(uP, uv + vec2(0., uTx.y)).xy + texture(uP, uv - vec2(0., uTx.y)).xy) * .25;
  vec2 f = mix(c, b, .12) * uK;
  vec2 d = uv - uM; d.x *= uA;
  f += uV * exp(-dot(d, d) / .01) * 6.;
  o = vec4(clamp(f, -1., 1.), 0., 1.);
}`;

  const FS_COR = `#version 300 es
precision highp float;
in vec2 uv; out vec4 o;
uniform vec2 uR; uniform float uT, uCampo; uniform vec3 uC[4]; uniform sampler2D uF;
vec3 lin(vec3 c){ return mix(c / 12.92, pow((c + .055) / 1.055, vec3(2.4)), step(.04045, c)); }
vec3 gama(vec3 c){ c = max(c, 0.); return mix(c * 12.92, 1.055 * pow(c, vec3(1. / 2.4)) - .055, step(.0031308, c)); }
vec3 paraLab(vec3 c){
  c = lin(c);
  vec3 lms = vec3(.4122214708 * c.r + .5363325363 * c.g + .0514459929 * c.b,
                  .2119034982 * c.r + .6806995451 * c.g + .1073969566 * c.b,
                  .0883024619 * c.r + .2817188376 * c.g + .6299787005 * c.b);
  lms = pow(lms, vec3(1. / 3.));
  return vec3(.2104542553 * lms.x + .7936177850 * lms.y - .0040720468 * lms.z,
              1.9779984951 * lms.x - 2.4285922050 * lms.y + .4505937099 * lms.z,
              .0259040371 * lms.x + .7827717662 * lms.y - .8086757660 * lms.z);
}
vec3 deLab(vec3 c){
  vec3 lms = vec3(c.x + .3963377774 * c.y + .2158037573 * c.z,
                  c.x - .1055613458 * c.y - .0638541728 * c.z,
                  c.x - .0894841775 * c.y - 1.2914855480 * c.z);
  lms = lms * lms * lms;
  return gama(vec3(4.0767416621 * lms.x - 3.3077115913 * lms.y + .2309699292 * lms.z,
                   -1.2684380046 * lms.x + 2.6097574011 * lms.y - .3413193965 * lms.z,
                   -.0041960863 * lms.x - .7034186147 * lms.y + 1.7076147010 * lms.z));
}
mat2 gira(float a){ float c = cos(a), s = sin(a); return mat2(c, -s, s, c); }
void main(){
  vec2 p = (uv - .5) * vec2(uR.x / uR.y, 1.);
  if (uCampo > .5) p -= gira(.6) * texture(uF, uv).xy;
  float t = uT * .3, soma = 0., peso = 0.;
  for (int i = 0; i < 4; i++){
    float fi = float(i);
    vec2 q = gira(689. * 2.3999632 + fi * 2.3999632) * p * .8 + vec2(fi * 1.3, fi * .7);
    for (int j = 2; j < 7; j++){
      float fj = float(j);
      q += .6 * sin(q.yx * fj * .55 + vec2(t * .9 + fi, t * .7 - fi) + fj) / fj;
    }
    vec2 ad = vec2(sin(t + fi * 1.7), cos(t * .8 + fi * 2.1));
    float v = .5 + .5 * sin(length(q.yx + ad * .2) * 3.8 + fi * fi + 3.1);
    float w = smoothstep(0., 1., .5 + .5 * sin(t * .5 + fi * 1.5708)) + .25;
    soma += v * w; peso += w;
  }
  float val = pow(clamp((soma / peso - .3) / .4, 0., 1.), 1.35);
  vec3 a0 = paraLab(uC[0]), a1 = paraLab(uC[1]), a2 = paraLab(uC[2]), a3 = paraLab(uC[3]);
  vec3 lab = val < .45 ? mix(a0, a1, smoothstep(0., .45, val))
           : val < .82 ? mix(a1, a2, smoothstep(.45, .82, val))
           : mix(a2, a3, smoothstep(.82, 1.08, val));
  vec3 c = deLab(lab) * 1.1;
  c = (c - .5) * 1.1 + .5;
  float ign = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715))));
  c += (ign - .5) * .08 / 8.;
  o = vec4(clamp(c, 0., 1.), 1.);
}`;

  const sh = (tipo, src) => { const s = gl.createShader(tipo); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { console.warn(gl.getShaderInfoLog(s)); return null; } return s; };
  const prog = fs => { const p = gl.createProgram(), v = sh(gl.VERTEX_SHADER, VS), f = sh(gl.FRAGMENT_SHADER, fs); if (!v || !f) return null; gl.attachShader(p, v); gl.attachShader(p, f); gl.bindAttribLocation(p, 0, 'a'); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) { console.warn(gl.getProgramInfoLog(p)); return null; } const u = {}; return { p, u: n => (n in u ? u[n] : (u[n] = gl.getUniformLocation(p, n))) }; };
  const pCor = prog(FS_COR);
  if (!pCor) return;
  const buf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);

  /* campo do empurrão: duas texturas de meia precisão que se alternam */
  const temFloat = !!gl.getExtension('EXT_color_buffer_float');
  const pCampo = temFloat ? prog(FS_CAMPO) : null;
  const CW = 160, CH = 90;
  const campos = [];
  if (pCampo) for (let k = 0; k < 2; k++) {
    const tx = gl.createTexture();
    gl.bindTexture(gl.TEXTURE_2D, tx);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA16F, CW, CH, 0, gl.RGBA, gl.HALF_FLOAT, null);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    const fb = gl.createFramebuffer();
    gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tx, 0);
    gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT);
    campos.push({ tx, fb });
  }
  gl.bindFramebuffer(gl.FRAMEBUFFER, null);

  /* ponteiro: posição e velocidade em coordenadas do painel (0 a 1), com a velocidade suavizada */
  const pn = cv.parentElement;
  let mx = .5, my = .5, ux = null, uy = null, vx = 0, vy = 0, bx = 0, by = 0;
  pn.addEventListener('pointermove', e => {
    const r = pn.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = 1 - (e.clientY - r.top) / r.height;
    if (ux !== null) { bx += x - ux; by += y - uy; }
    ux = x; uy = y; mx = x; my = y;
  }, { passive: true });
  pn.addEventListener('pointerleave', () => { ux = uy = null; });

  let w = 0, h = 0;
  const mede = () => {
    const esc = Math.min(devicePixelRatio || 1, 1.5) * .6;
    w = Math.max(1, Math.round(cv.clientWidth * esc)); h = Math.max(1, Math.round(cv.clientHeight * esc));
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
  };
  mede();
  addEventListener('resize', mede);

  let atual = 0, t0 = performance.now(), antes = t0, rodando = false, visivel = true;
  const quadroCapa = agora => {
    const dt = Math.min(.05, (agora - antes) / 1000); antes = agora;
    const k = 1 - Math.pow(.75, dt * 60);
    vx += (bx - vx) * k; vy += (by - vy) * k; bx = by = 0;
    if (pCampo) {
      const de = campos[atual], para = campos[1 - atual];
      gl.useProgram(pCampo.p);
      gl.bindFramebuffer(gl.FRAMEBUFFER, para.fb);
      gl.viewport(0, 0, CW, CH);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, de.tx);
      gl.uniform1i(pCampo.u('uP'), 0);
      gl.uniform2f(pCampo.u('uTx'), 1 / CW, 1 / CH);
      gl.uniform2f(pCampo.u('uM'), mx, my);
      gl.uniform2f(pCampo.u('uV'), vx, vy);
      gl.uniform1f(pCampo.u('uK'), Math.pow(.96, dt * 60));
      gl.uniform1f(pCampo.u('uA'), cv.clientWidth / Math.max(1, cv.clientHeight));
      gl.drawArrays(gl.TRIANGLES, 0, 3);
      atual = 1 - atual;
    }
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.viewport(0, 0, w, h);
    gl.useProgram(pCor.p);
    gl.uniform2f(pCor.u('uR'), w, h);
    gl.uniform1f(pCor.u('uT'), reduce ? 6 : (agora - t0) / 1000);
    gl.uniform3fv(pCor.u('uC'), cores);
    gl.uniform1f(pCor.u('uCampo'), pCampo ? 1 : 0);
    if (pCampo) { gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, campos[atual].tx); gl.uniform1i(pCor.u('uF'), 0); }
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (rodando) requestAnimationFrame(quadroCapa);
  };
  const liga = () => { if (rodando || reduce || !visivel || document.hidden) return; rodando = true; antes = performance.now(); requestAnimationFrame(quadroCapa); };
  const desliga = () => { rodando = false; };
  new IntersectionObserver(es => { visivel = es[0].isIntersecting; visivel ? liga() : desliga(); }).observe(cv);
  document.addEventListener('visibilitychange', () => { document.hidden ? desliga() : liga(); });
  if (reduce) requestAnimationFrame(quadroCapa); else liga();
})();

/* ISO 9001: caixas que abrem uma de cada vez, como o acordeão das perguntas do site */
$$('.sb-iso-f .qa-q').forEach(b => b.addEventListener('click', () => {
  const it = b.closest('.qa'), abrir = !it.classList.contains('open');
  $$('.sb-iso-f .qa.open').forEach(o => { o.classList.remove('open'); o.querySelector('.qa-q').setAttribute('aria-expanded', 'false'); });
  if (abrir) { it.classList.add('open'); b.setAttribute('aria-expanded', 'true'); }
}));

/* Rumo em Movimento: no desktop, a galeria corre na horizontal enquanto a página desce (a seção ganha a altura do percurso) */
const gal = $('.sb-rm-gal'), galTr = $('.sb-rm-tr');
const galLargo = () => !reduce && matchMedia('(min-width:961px)').matches;
const galMede = () => {
  if (!gal || !galTr) return;
  if (!galLargo()) { gal.style.height = ''; galTr.style.transform = ''; return; }
  const sobra = Math.max(0, galTr.scrollWidth - document.documentElement.clientWidth);
  gal.style.height = (innerHeight + sobra) + 'px';
  gal.dataset.sobra = sobra;
};

function quadro(){
  const vh = innerHeight;
  if (gal && galLargo()) {
    const r = gal.getBoundingClientRect(), sobra = +gal.dataset.sobra || 0;
    const k = Math.min(1, Math.max(0, -r.top / Math.max(1, r.height - vh)));
    galTr.style.transform = `translate3d(${(-k * sobra).toFixed(1)}px,0,0)`;
  }
}
let pedido = false;
const agenda = () => { if (pedido) return; pedido = true; requestAnimationFrame(() => { pedido = false; quadro(); }); };
addEventListener('scroll', agenda, { passive: true });
addEventListener('resize', () => { galMede(); agenda(); });
addEventListener('load', () => { galMede(); quadro(); });
galMede();
quadro();
