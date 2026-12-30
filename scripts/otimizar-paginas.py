# Otimiza as páginas publicadas para buscadores, assistentes de IA e celular (E112, 2026-12-18).
#
# Rode depois de gerar ou editar qualquer página:
#   python scripts/otimizar-paginas.py
#
# O script pode rodar quantas vezes for preciso: o que já está otimizado fica igual. Ele faz, em cada página:
# - título entre 50 e 60 caracteres e descrição entre 120 e 160 (tabela META abaixo), Open Graph e link canônico;
# - dados estruturados (JSON-LD, Schema.org) da Rumo e da página, a partir dos fatos já publicados no rodapé;
# - fontes do Google carregadas sem travar a página e bibliotecas (GSAP, Lenis) com defer;
# - imagens: PNG e JPG trocados por WebP, versões menores para o celular (srcset) e texto alternativo em todas;
# - links só com ícone ganham texto para leitores de tela e buscadores;
# - llms.txt, llms-full.txt e robots.txt na raiz, com o conteúdo público das páginas.
import html
import io
import json
import os
import re
import sys
from html.parser import HTMLParser

from PIL import Image

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
BASE = 'https://rumosolucoes.com/'
MARCA = ' | Rumo Soluções'

# página (pasta) -> título e descrição; sem "d", a descrição atual já está entre 120 e 160 caracteres
META = {
    '': {'t': 'Outsourcing de TI e Software sob Medida', 'd': 'Desde 1997, a Rumo oferece terceirização de profissionais de TI, infraestrutura, cibersegurança, software, aplicativos e inteligência artificial.'},
    'contato/': {'t': 'Contato: fale com um especialista em TI', 'd': 'Fale com a Rumo Soluções por formulário, e-mail ou WhatsApp: terceirização de profissionais de TI, softwares, aplicativos, agentes de IA e infraestrutura.'},
    'blog/': {'t': 'Blog: outsourcing de TI, software e IA'},
    'blog/outsourcing-de-ti-o-que-e/': {'t': 'Outsourcing de TI: o que é e quando usar'},
    'blog/rag-fine-tuning-mcp-vibe-coding/': {'t': 'RAG, Fine-Tuning, MCP e Vibe Coding'},
    'blog/retrospectiva-2026-rumo-a-2027/': {'t': 'Retrospectiva 2026: cultura, IA e ISO 9001'},
    'servicos/terceirizacao/': {'t': 'Terceirização de Profissionais de TI', 'servico': 'Terceirização de profissionais de TI'},
    'servicos/softwares-e-aplicativos/': {'t': 'Softwares e Aplicativos sob Medida', 'servico': 'Desenvolvimento de softwares e aplicativos'},
    'servicos/inteligencia-artificial/': {'t': 'Agentes de IA sob Medida para Empresas', 'servico': 'Agentes de inteligência artificial'},
    'servicos/infraestrutura/': {'t': 'Infraestrutura e Cibersegurança com NOC 24/7', 'servico': 'Infraestrutura e cibersegurança'},
    'produtos/outsourcing/': {'t': 'Outsourcing de TI para Bancos e Indústrias', 'servico': 'Outsourcing de TI', 'd': 'Outsourcing de TI da Rumo: especialistas seniores e squads ágeis alocados com corresponsabilidade pela operação, para bancos, seguradoras e indústrias.'},
    'produtos/pricefleet/': {'t': 'PriceFleet: Precificação de Locação de Frota', 'servico': 'PriceFleet'},
    'produtos/datacar/': {'t': 'DataCar: Inteligência de Preço de Veículos', 'servico': 'DataCar Navigator', 'd': 'DataCar Navigator, a plataforma da Rumo que transforma anúncios de veículos em inteligência de preço: média por região, comparativo FIPE, giro e depreciação.'},
    'produtos/sgae/': {'t': 'SGAE: Sistema para Saneamento Básico', 'servico': 'SGAE'},
    'produtos/genial/': {'t': 'Genial: Sistema de Controle de Ponto por App', 'servico': 'Genial'},
    'produtos/telemedicina-veterinaria/': {'t': 'Case: App de Telemedicina Veterinária', 'd': 'Case de telemedicina veterinária: a Rumo redesenhou um app legado e o levou ao Brasil e aos EUA, com consulta por vídeo 24h e receita com assinatura digital.'},
    'produtos/agente-rh/': {'t': 'Agente de RH: Triagem de Currículos com IA', 'servico': 'Agente de RH', 'd': 'Agente de RH da Rumo AI: triagem de currículos, qualificação de candidatos pelo WhatsApp e agendamento de entrevistas, com o RH no controle das decisões.'},
    'sobre/': {'t': 'Sobre a Rumo: História, Cultura e ISO 9001', 'tipo': 'AboutPage', 'd': 'A Rumo Soluções desde 1997: nossa história, a cultura de RH e liderança presentes, o Rumo em Movimento, 4 anos seguidos no GPTW e certificação ISO 9001.'},
    'sobre/politica-de-privacidade/': {'t': 'Política de Privacidade e Proteção de Dados', 'd': 'Política de Privacidade da Rumo Soluções: como coletamos, usamos, armazenamos, compartilhamos e protegemos dados pessoais no site, conforme a LGPD.'},
    'sobre/politica-de-qualidade/': {'t': 'Política de Qualidade: Certificação ISO 9001', 'd': 'Política de Qualidade da Rumo Soluções: foco no cliente, melhoria contínua, valorização humana e proteção de dados, com certificação ISO 9001.'},
}
META['contato/']['tipo'] = 'ContactPage'

# Texto alternativo das imagens que estão sem (quando a mesma imagem já tem texto em outra página, ele é reaproveitado)
ALT = {
    'antonio-f': 'Foto de Antonio F.',
    'guilherme-m': 'Foto de Guilherme M.',
    'maria-eduarda-q': 'Foto de Maria Eduarda Q.',
    'hero-imagem': 'Profissional apresentando entre ícones de código, processador e nuvem',
    'codigo': 'Desenvolvedora sorrindo diante de painéis com linguagens de programação',
    'datacenter': 'Profissionais conversando com um notebook em um data center',
    'pagamento': 'Mulher pagando por aproximação com o celular',
    'predio': 'Prédios corporativos espelhados vistos de baixo',
    'reuniao': 'Reunião de trabalho com notebook',
    'card-aplicativos': 'Celular com aplicativo desenvolvido sob medida',
    'card-sistemas': 'Notebook com o painel de um sistema de gestão',
    'card-sustentacao': 'Notebook com a tela de um sistema em sustentação',
    'hero-profissional': 'Profissional de tecnologia em fundo escuro',
    'hero-digital': 'Fluxo de dados digitais em azul',
    'pricefleet-concessionaria': 'Consultor usando o PriceFleet em uma concessionária',
    'datacar/hero': 'Mulher segurando a chave de um carro em uma loja de veículos',
    'genial/hero': 'Mulher mostrando o app Genial no celular',
    'sgae/hero': 'Notebook com a página do SGAE',
    'avatar-1': 'Avatar ilustrado de um colaborador',
    'avatar-2': 'Avatar ilustrado de um colaborador',
    'avatar-3': 'Avatar ilustrado de um colaborador',
}

LARGURAS = (480, 800, 1200)  # versões para o celular; só as menores que a imagem original

ORG = {
    '@type': 'Organization', '@id': BASE + '#organizacao', 'name': 'Rumo Soluções', 'legalName': 'Rumo Informática Ltda.',
    'url': BASE, 'foundingDate': '1997', 'taxID': '06.198.864/0001-46', 'email': 'comercial@rumosolucoes.com',
    'telephone': '+55-31-98325-6299',
    'address': {'@type': 'PostalAddress', 'streetAddress': 'Av. Prefeito João Daher, 1045, Lundcéia', 'addressLocality': 'Lagoa Santa',
                'addressRegion': 'MG', 'addressCountry': 'BR'},
    'sameAs': ['https://www.linkedin.com/company/rumo-tecnologia/', 'https://www.instagram.com/rumo.solucoes/',
               'https://www.facebook.com/rumo.solucoes', 'https://www.tiktok.com/@rumo.solucoes'],
}
SITE = {'@type': 'WebSite', '@id': BASE + '#site', 'url': BASE, 'name': 'Rumo Soluções', 'inLanguage': 'pt-BR', 'publisher': {'@id': ORG['@id']}}

ler = lambda p: io.open(p, encoding='utf8').read()


def gravar(p, s):
    with io.open(p, 'w', encoding='utf8', newline='') as f:
        f.write(s)


def paginas():
    for pasta in META:
        yield pasta, os.path.join(RAIZ, pasta, 'index.html')
    yield '404', os.path.join(RAIZ, '404.html')


# ---------------------------------------------------------------- imagens
def arquivo_da_imagem(pagina, src):
    caminho = src.split('?')[0]
    if caminho.startswith('http') or caminho.startswith('data:'):
        return None
    base = RAIZ if pagina == '404' else os.path.join(RAIZ, pagina)
    p = os.path.normpath(os.path.join(base, caminho))
    return p if os.path.isfile(p) else None


def webp_de(arquivo):
    """WebP ao lado de um PNG/JPG; só fica se for menor que o original."""
    destino = os.path.splitext(arquivo)[0] + '.webp'
    if not os.path.exists(destino) or os.path.getmtime(destino) < os.path.getmtime(arquivo):
        im = Image.open(arquivo)
        im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
        im.save(destino, 'WEBP', quality=86, method=6)
    return destino if os.path.getsize(destino) < os.path.getsize(arquivo) else None


def variantes(arquivo):
    """Versões menores da imagem para o srcset: [(largura, arquivo)]."""
    if arquivo.lower().endswith('.svg') or arquivo.lower().endswith('.gif'):
        return [], 0
    with Image.open(arquivo) as im:
        largura, altura = im.size
        lista = []
        for w in LARGURAS:
            if w >= largura * 0.9:
                continue
            destino = '%s-%dw.webp' % (os.path.splitext(arquivo)[0], w)
            if not os.path.exists(destino) or os.path.getmtime(destino) < os.path.getmtime(arquivo):
                copia = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
                copia.resize((w, round(altura * w / largura)), Image.LANCZOS).save(destino, 'WEBP', quality=82, method=6)
            lista.append((w, destino))
    return lista, largura


def alts_conhecidos(htmls):
    conhecidos = {}
    for h in htmls:
        for tag in re.findall(r'<img\b[^>]*>', h):
            src = re.search(r'\bsrc="([^"]+)"', tag)
            alt = re.search(r'\balt="([^"]+)"', tag)
            if src and alt:
                conhecidos.setdefault(chave_alt(src.group(1)), alt.group(1))
    return conhecidos


def chave_alt(src):
    caminho = src.split('?')[0]
    nome = os.path.splitext(os.path.basename(caminho))[0]
    nome = re.sub(r'-\d+w$', '', nome)
    pasta = os.path.basename(os.path.dirname(caminho))
    return pasta + '/' + nome


def texto_alt(src, conhecidos):
    k = chave_alt(src)
    if k in conhecidos:
        return conhecidos[k]
    nome = k.split('/')[1]
    for chave in (k, nome):
        if chave in ALT:
            return ALT[chave]
    return None


def otimizar_imagens(pagina, h, conhecidos, faltando):
    def troca(m):
        tag = m.group(0)
        src_m = re.search(r'\bsrc="([^"]+)"', tag)
        if not src_m or "'" in src_m.group(1) or '${' in src_m.group(1):
            return tag  # imagens montadas por script
        src = src_m.group(1)
        arquivo = arquivo_da_imagem(pagina, src)
        if arquivo and re.search(r'\.(png|jpe?g)$', arquivo, re.I):
            novo = webp_de(arquivo)
            if novo:
                src_novo = re.sub(r'\.(png|jpe?g)(\?|$)', r'.webp\2', src, flags=re.I)
                tag = tag.replace('src="%s"' % src, 'src="%s"' % src_novo)
                src, arquivo = src_novo, novo
        if arquivo and 'srcset=' not in tag:
            lista, largura = variantes(arquivo)
            if lista:
                pasta_src = src.split('?')[0].rsplit('/', 1)[0] + '/' if '/' in src else ''
                itens = ['%s%s %dw' % (pasta_src, os.path.basename(a), w) for w, a in lista] + ['%s %dw' % (src, largura)]
                tag = tag.replace('src="%s"' % src, 'src="%s" srcset="%s" sizes="100vw"' % (src, ', '.join(itens)), 1)
        if re.search(r'\balt=""', tag) or not re.search(r'\balt=', tag):
            alt = texto_alt(src, conhecidos)
            if alt:
                alt = html.escape(alt, quote=True)
                tag = re.sub(r'\balt=""', 'alt="%s"' % alt, tag) if 'alt=' in tag else tag.replace('<img', '<img alt="%s"' % alt, 1)
            else:
                faltando.add(src)
        return tag

    return re.sub(r'<img\b[^>]*>', troca, h)


# ---------------------------------------------------------------- cabeçalho: título, descrição, canônico, Open Graph, JSON-LD
def meta_tag(h, attr, nome, valor):
    valor = html.escape(valor, quote=True)
    padrao = r'<meta %s="%s" content="[^"]*">' % (attr, re.escape(nome))
    novo = '<meta %s="%s" content="%s">' % (attr, nome, valor)
    if re.search(padrao, h):
        return re.sub(padrao, lambda m: novo, h, count=1)
    return h.replace('</title>', '</title>\n' + novo, 1)


def otimizar_cabecalho(pasta, h, erros):
    cfg = META[pasta]
    titulo = cfg['t'] + MARCA
    atual = re.search(r'<meta name="description" content="([^"]*)">', h)
    descricao = cfg.get('d') or html.unescape(atual.group(1) if atual else '')
    if not 50 <= len(titulo) <= 60:
        erros.append('%s: título com %d caracteres' % (pasta or '/', len(titulo)))
    if not 120 <= len(descricao) <= 160:
        erros.append('%s: descrição com %d caracteres' % (pasta or '/', len(descricao)))
    url = BASE + pasta
    h = re.sub(r'<title>[^<]*</title>', lambda m: '<title>%s</title>' % html.escape(titulo, quote=False), h, count=1)
    h = meta_tag(h, 'name', 'description', descricao)
    if 'rel="canonical"' not in h:
        h = h.replace('</title>', '</title>\n<link rel="canonical" href="%s">' % url, 1)
    if pasta.startswith('blog/'):
        return h  # artigos e a lista do blog já têm Open Graph e JSON-LD próprios (gerador do blog)
    for nome, valor in (('og:type', 'website'), ('og:locale', 'pt_BR'), ('og:site_name', 'Rumo Soluções'),
                        ('og:title', titulo), ('og:description', descricao), ('og:url', url)):
        h = meta_tag(h, 'property', nome, valor)
    pagina = {'@type': cfg.get('tipo', 'WebPage'), '@id': url + '#pagina', 'url': url, 'name': cfg['t'], 'description': descricao,
              'inLanguage': 'pt-BR', 'isPartOf': {'@id': SITE['@id']}, 'publisher': {'@id': ORG['@id']}}
    grafo = [ORG, SITE, pagina]
    if pasta:
        pagina['breadcrumb'] = {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': BASE},
            {'@type': 'ListItem', 'position': 2, 'name': cfg['t'], 'item': url}]}
    if cfg.get('servico'):
        servico = {'@type': 'Service', '@id': url + '#servico', 'name': cfg['servico'], 'description': descricao, 'url': url,
                   'provider': {'@id': ORG['@id']}, 'areaServed': {'@type': 'Country', 'name': 'Brasil'}}
        pagina['mainEntity'] = {'@id': servico['@id']}
        grafo.append(servico)
    ld = json.dumps({'@context': 'https://schema.org', '@graph': grafo}, ensure_ascii=False, separators=(',', ':'))
    bloco = '<script type="application/ld+json" data-rumo-ld>%s</script>' % ld
    if 'data-rumo-ld' in h:
        h = re.sub(r'<script type="application/ld\+json" data-rumo-ld>.*?</script>', lambda m: bloco, h, count=1, flags=re.S)
    else:
        h = h.replace('</head>', bloco + '\n</head>', 1)
    return h


# ---------------------------------------------------------------- carregamento: fontes e scripts
def otimizar_carregamento(h):
    # fontes do Google sem travar a primeira pintura (a versão em <noscript> leva data-fonte para não ser convertida de novo)
    h = re.sub(r'<link rel="stylesheet" href="(https://fonts\.googleapis\.com/[^"]+)">',
               lambda m: ('<link rel="preload" as="style" href="%s" onload="this.onload=null;this.rel=\'stylesheet\'">'
                          '<noscript><link rel="stylesheet" data-fonte href="%s"></noscript>') % (m.group(1), m.group(1)), h)
    # bibliotecas com defer; os scripts da página que vêm depois delas viram módulos, que rodam na mesma ordem, depois delas
    primeira = re.search(r'<script src="https://(cdnjs\.cloudflare\.com|cdn\.jsdelivr\.net)/', h)
    if not primeira:
        return h
    antes, depois = h[:primeira.start()], h[primeira.start():]
    depois = re.sub(r'<script src="(https://[^"]+)"((?:(?!\bdefer\b)[^>])*)></script>', r'<script src="\1"\2 defer></script>', depois)

    def modulo(m):
        attrs, corpo = m.group(1), m.group(2)
        if 'src=' in attrs or 'type=' in attrs or 'currentScript' in corpo:
            return m.group(0)
        return '<script type="module"%s>%s</script>' % (attrs, corpo)

    depois = re.sub(r'<script((?:\s[^>]*)?)>(.*?)</script>', modulo, depois, flags=re.S)
    return antes + depois


# ---------------------------------------------------------------- links só com ícone
SR_ONLY = '.sr-only{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}'


def otimizar_links(h):
    def troca(m):
        tag, corpo = m.group(1), m.group(2)
        rotulo = re.search(r'\baria-label="([^"]+)"', tag)
        if not rotulo or 'sr-only' in corpo or re.sub(r'<[^>]+>', '', corpo).strip():
            return m.group(0)
        texto = re.sub(r'\s*\(abre em nova aba\)', '', rotulo.group(1))
        return '%s%s<span class="sr-only">%s</span></a>' % (tag, corpo, texto)

    h2 = re.sub(r'(<a\b[^>]*>)(.*?)</a>', troca, h, flags=re.S)
    # a regra entra sempre que a página usa sr-only: páginas geradas (blog) podem trazer o texto pronto do menu copiado
    if 'class="sr-only"' in h2 and '.sr-only{' not in h2:
        h2 = h2.replace('</style>', SR_ONLY + '\n</style>', 1)
    return h2


def otimizar_fontes_pequenas(h):
    return re.sub(r'font-size:\s*11px', 'font-size:var(--text-label)', h)


# ---------------------------------------------------------------- llms.txt e llms-full.txt
class Texto(HTMLParser):
    VAZIOS = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'wbr', 'area', 'col', 'embed', 'track', 'param'}
    PULAR = {'script', 'style', 'svg', 'noscript', 'header', 'footer', 'nav', 'template', 'video', 'form', 'button', 'dialog'}
    BLOCOS = {'p', 'div', 'section', 'article', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'blockquote', 'figcaption', 'dt', 'dd', 'tr', 'summary', 'details'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pilha, self.pular, self.partes, self.no_main = [], 0, [], False

    def handle_starttag(self, tag, attrs):
        if tag in self.VAZIOS:
            if tag == 'br' and not self.pular:
                self.partes.append('\n')
            return
        if not self.pular:
            self.partes.append(' ')  # palavras em elementos vizinhos não se colam
        a = dict(attrs)
        esconde = tag in self.PULAR or a.get('aria-hidden') == 'true' or 'hidden' in a or 'sr-only' in (a.get('class') or '')
        self.pilha.append((tag, esconde))
        if esconde:
            self.pular += 1
        if not self.pular and tag in self.BLOCOS:
            prefixo = {'h1': '# ', 'h2': '## ', 'h3': '### ', 'h4': '#### ', 'li': '- '}.get(tag, '')
            self.partes.append('\n' + prefixo)

    def handle_endtag(self, tag):
        if tag in self.VAZIOS:
            return
        if not self.pular:
            self.partes.append(' ')
        while self.pilha:
            t, esconde = self.pilha.pop()
            if esconde:
                self.pular -= 1
            if t == tag:
                break
        if not self.pular and tag in self.BLOCOS:
            self.partes.append('\n')

    def handle_data(self, data):
        if not self.pular:
            self.partes.append(re.sub(r'\s+', ' ', data))

    def texto(self):
        linhas = [re.sub(r' ([,.;:!?)])', r'\1', re.sub(r'\s+', ' ', l)).strip() for l in ''.join(self.partes).split('\n')]
        saida, anterior = [], None
        for l in linhas:
            if not l or l in ('-', '#', '##', '###') or l == anterior:
                continue
            saida.append(l)
            anterior = l
        return '\n'.join(saida)


def texto_da_pagina(h):
    m = re.search(r'<main\b.*?</main>', h, re.S)
    p = Texto()
    p.feed(m.group(0) if m else h)
    return p.texto()


GRUPOS = [
    ('Serviços', ['servicos/terceirizacao/', 'servicos/softwares-e-aplicativos/', 'servicos/inteligencia-artificial/', 'servicos/infraestrutura/']),
    ('Produtos e cases', ['produtos/outsourcing/', 'produtos/pricefleet/', 'produtos/datacar/', 'produtos/sgae/', 'produtos/genial/',
                          'produtos/agente-rh/', 'produtos/telemedicina-veterinaria/']),
    ('Empresa', ['sobre/', 'sobre/politica-de-qualidade/', 'sobre/politica-de-privacidade/', 'contato/']),
    ('Blog', ['blog/', 'blog/retrospectiva-2026-rumo-a-2027/', 'blog/outsourcing-de-ti-o-que-e/', 'blog/rag-fine-tuning-mcp-vibe-coding/']),
]

RESUMO = ('> A Rumo Soluções (Rumo Informática Ltda.) é uma empresa de tecnologia de Lagoa Santa (MG), desde 1997. '
          'Oferece terceirização de profissionais de TI, desenvolvimento de softwares e aplicativos, agentes de inteligência '
          'artificial (Rumo AI) e infraestrutura e cibersegurança, além de produtos próprios como PriceFleet, DataCar Navigator, '
          'SGAE, Genial e Agente de RH.')
CONTATO = ('## Contato\n\n- Site: https://rumosolucoes.com/\n- Formulário: https://rumosolucoes.com/contato/\n'
           '- E-mail: comercial@rumosolucoes.com\n- WhatsApp comercial: +55 31 98325-6299\n'
           '- Endereço: Av. Prefeito João Daher, 1045, Lundcéia, Lagoa Santa, MG, Brasil\n'
           '- Vagas: https://jobs.compleo.app/rumosolucoes/joblist\n')


def gerar_llms(dados):
    curto = ['# Rumo Soluções', '', RESUMO, '',
             'Este arquivo resume o site para assistentes de IA. O conteúdo completo das páginas está em '
             'https://rumosolucoes.com/llms-full.txt.', '']
    for grupo, pastas in GRUPOS:
        curto.append('## ' + grupo)
        curto.append('')
        for p in pastas:
            t, d, _ = dados[p]
            curto.append('- [%s](%s%s): %s' % (t, BASE, p, d))
        curto.append('')
    curto.append(CONTATO)
    completo = ['# Rumo Soluções: conteúdo completo do site', '', RESUMO, '', CONTATO]
    for p in [''] + [x for _, ps in GRUPOS for x in ps]:
        t, d, corpo = dados[p]
        completo += ['---', '', '# %s' % t, '', 'Endereço: %s%s' % (BASE, p), '', d, '', corpo, '']
    gravar(os.path.join(RAIZ, 'llms.txt'), '\n'.join(curto))
    gravar(os.path.join(RAIZ, 'llms-full.txt'), '\n'.join(completo))
    gravar(os.path.join(RAIZ, 'robots.txt'),
           'User-agent: *\nAllow: /\n\nSitemap: https://rumosolucoes.com/sitemap.xml\n')


# ---------------------------------------------------------------- principal
def main():
    lidas = {pasta: ler(caminho) for pasta, caminho in paginas()}
    conhecidos = alts_conhecidos(lidas.values())
    erros, faltando, dados = [], set(), {}
    for pasta, caminho in paginas():
        h = lidas[pasta]
        if pasta != '404':
            h = otimizar_cabecalho(pasta, h, erros)
        h = otimizar_carregamento(h)
        h = otimizar_imagens(pasta, h, conhecidos, faltando)
        h = otimizar_links(h)
        h = otimizar_fontes_pequenas(h)
        if h != lidas[pasta]:
            gravar(caminho, h)
        if pasta != '404':
            t = html.unescape(re.search(r'<title>([^<]*)</title>', h).group(1))
            d = html.unescape(re.search(r'<meta name="description" content="([^"]*)">', h).group(1))
            dados[pasta] = (t, d, texto_da_pagina(h))
    gerar_llms(dados)
    for e in erros:
        print('ERRO', e)
    for f in sorted(faltando):
        print('SEM TEXTO ALTERNATIVO', f)
    print('ok: %d páginas' % len(lidas))
    return 1 if erros else 0


if __name__ == '__main__':
    sys.exit(main())
