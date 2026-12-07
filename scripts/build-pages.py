"""Gera index.html e as páginas estáticas de serviço a partir de api/_content/services.json.

Uso: python3 scripts/build-pages.py
Cada página é HTML estático puro (sem bundle JS inline), com CSS/fontes externos
cacheáveis, conteúdo completo pré-renderizado, FAQ visível e JSON-LD (Service,
LocalBusiness, BreadcrumbList e FAQPage).
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://auraproducoeseeventos.com.br'
WHATS = 'https://wa.me/5521966137637'
HOME_TITLE = 'Aura Produções | Mobília e Experiências para Eventos RJ'
HOME_DESC = (
    'Mobília, plataforma 360°, tequileiro, story maker, podcast e chopeira móvel '
    'para casamentos, 15 anos e eventos no RJ. Peça seu orçamento!'
)

PAGES = json.loads((ROOT / 'api' / '_content' / 'services.json').read_text(encoding='utf-8'))


def esc(x):
    return html.escape(str(x), quote=True)


def head_block(title, desc, url, image, ld):
    return (
        f'  <title>{esc(title)}</title>\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'  <meta name="description" content="{esc(desc)}">\n'
        f'  <link rel="canonical" href="{url}">\n'
        '  <meta name="robots" content="index, follow, max-image-preview:large">\n'
        '  <meta name="theme-color" content="#0f0a1e">\n'
        '  <meta property="og:type" content="website">\n'
        '  <meta property="og:locale" content="pt_BR">\n'
        '  <meta property="og:site_name" content="Aura Produções e Eventos">\n'
        f'  <meta property="og:title" content="{esc(title)}">\n'
        f'  <meta property="og:description" content="{esc(desc)}">\n'
        f'  <meta property="og:url" content="{url}">\n'
        f'  <meta property="og:image" content="{image}">\n'
        '  <meta name="twitter:card" content="summary_large_image">\n'
        f'  <meta name="twitter:title" content="{esc(title)}">\n'
        f'  <meta name="twitter:description" content="{esc(desc)}">\n'
        f'  <meta name="twitter:image" content="{image}">\n'
        '  <link rel="stylesheet" href="/css/site.css">\n'
        f'  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    )


def header_html(current_slug):
    nav_items = []
    for p in PAGES:
        cls = 'nav-btn is-active' if p['slug'] == current_slug else 'nav-btn'
        aria = ' aria-current="page"' if p['slug'] == current_slug else ''
        nav_items.append(f'<a class="{cls}" href="/{p["slug"]}"{aria}>{esc(p["short"])}</a>')
    nav_items.append('<a class="nav-btn" href="/blog">Blog</a>')
    return (
        '<header class="site-header">\n'
        '  <div class="site-hdr">\n'
        '    <a class="nav-btn site-brand" href="/" aria-label="Aura Produções e Eventos — Início">\n'
        '      <span class="site-brand-inner">'
        '<img src="/img/aura-symbol-pink.svg" alt="" width="30" height="28">'
        '<span class="site-brand-ur">UR</span>'
        '<img src="/img/aura-symbol-cyan.svg" alt="" width="30" height="28">'
        '</span>\n'
        '    </a>\n'
        f'    <nav class="site-nav" aria-label="Serviços">{"".join(nav_items)}</nav>\n'
        f'    <a class="cta site-cta" rel="noopener" href="{WHATS}">Garantir minha data</a>\n'
        '  </div>\n'
        '</header>\n'
    )


def footer_html():
    return (
        '<footer class="site-footer">\n'
        '  <div class="site-footer-inner">\n'
        '    <div class="footer-copy">\n'
        '      <span class="footer-title">MONTE O SEU PACOTE E GARANTA SUA DATA.</span>\n'
        '      <span class="eyebrow">AS AGENDAS SÃO LIMITADAS.</span>\n'
        '    </div>\n'
        '    <div class="btn-row">\n'
        f'      <a class="cta" rel="noopener" href="{WHATS}">WhatsApp 21 96613-7637</a>\n'
        '      <a class="ghost" rel="noopener" href="https://instagram.com/">Instagram</a>\n'
        '    </div>\n'
        '  </div>\n'
        '</footer>\n'
    )


def document(title, desc, url, image, ld, current_slug, main_html):
    return (
        '<!DOCTYPE html>\n'
        '<html lang="pt-BR">\n'
        '<head>\n'
        '  <meta charset="utf-8">\n'
        '  <link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
        '  <link rel="icon" href="/favicon-32.png" sizes="32x32">\n'
        '  <link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
        + head_block(title, desc, url, image, ld)
        + '</head>\n'
        '<body>\n'
        + header_html(current_slug)
        + main_html
        + footer_html()
        + '</body>\n'
        '</html>\n'
    )


def render_home():
    cards = []
    for p in PAGES:
        cards.append(
            f'<a class="card" href="/{p["slug"]}">'
            f'<img class="card-img" src="/img/{p["img"]}.webp" alt="{esc(p["name"])}" loading="lazy" decoding="async" width="400" height="240">'
            '<div class="card-body">'
            f'<span class="card-num">{esc(p["n"])}</span>'
            f'<span class="card-title">{esc(p["name"].upper())}</span>'
            f'<span class="card-lead">{esc(p["lead"])}</span>'
            '<span class="card-more">SAIBA MAIS →</span>'
            '</div></a>'
        )
    return (
        '<main>\n'
        '  <section class="hero-home">\n'
        '    <div class="hero-home-inner">\n'
        '      <div class="eyebrow">CASAMENTOS · ANIVERSÁRIOS · 15 ANOS · CORPORATIVOS</div>\n'
        '      <h1>SEU EVENTO MERECE SER INESQUECÍVEL.</h1>\n'
        '      <p class="hero-home-sub">Experiências que fazem a festa subir de nível — e viram conteúdo compartilhável. Escolha os serviços e monte o seu combo no Rio de Janeiro.</p>\n'
        '      <div class="btn-row">\n'
        f'        <a class="cta" rel="noopener" href="{WHATS}">Montar meu pacote</a>\n'
        '        <a class="ghost" href="#servicos">Ver serviços</a>\n'
        '      </div>\n'
        '    </div>\n'
        '  </section>\n'
        '  <section id="servicos" class="section-wrap">\n'
        '    <div class="section-divider">\n'
        '      <span class="line-pink"></span>\n'
        '      <h2>EXPERIÊNCIAS</h2>\n'
        '      <span class="line-cyan"></span>\n'
        '    </div>\n'
        f'    <div class="cards-grid">{"".join(cards)}</div>\n'
        '  </section>\n'
        '</main>\n'
    )


def render_service(p):
    points_html = ''.join(
        f'<div class="point-card"><h2 class="point-title">{esc(pt["t"])}</h2><p class="point-desc">{esc(pt["d"])}</p></div>'
        for pt in p.get('points', [])
    )

    catalog_html = ''
    if p.get('items'):
        items = ''.join(
            f'<div class="catalog-card"><span class="catalog-cat">{esc(it["cat"])}</span><span class="catalog-name">{esc(it["name"])}</span></div>'
            for it in p['items']
        )
        catalog_html = (
            '    <div class="catalog-block">\n'
            '      <div class="section-divider">\n'
            '        <span class="line-pink"></span>\n'
            '        <h2>CATÁLOGO</h2>\n'
            '        <span class="line-cyan"></span>\n'
            '      </div>\n'
            f'      <div class="catalog-grid">{items}</div>\n'
            '    </div>\n'
        )

    faq_html = ''
    if p.get('faq'):
        faq_items = ''.join(
            f'<details class="faq-item" open><summary>{esc(f["q"])}</summary><p>{esc(f["a"])}</p></details>'
            for f in p['faq']
        )
        faq_html = (
            '    <div class="faq-block">\n'
            '      <div class="section-divider">\n'
            '        <span class="line-pink"></span>\n'
            '        <h2>PERGUNTAS FREQUENTES</h2>\n'
            '        <span class="line-cyan"></span>\n'
            '      </div>\n'
            f'      <div class="faq-list">{faq_items}</div>\n'
            '    </div>\n'
        )

    return (
        '<main>\n'
        '  <section class="hero-detail">\n'
        '    <div class="hero-detail-inner">\n'
        '      <div class="hero-detail-copy">\n'
        '        <a class="nav-btn" href="/" style="padding-left:0;align-self:flex-start">← Todos os serviços</a>\n'
        f'        <span class="hero-detail-tag">{esc(p["n"])} · {esc(p["tag"])}</span>\n'
        f'        <h1>{esc(p["h1"])}</h1>\n'
        f'        <p class="hero-detail-lead">{esc(p["lead"])}</p>\n'
        f'        <p class="hero-detail-desc">{esc(p["body"])}</p>\n'
        '        <div class="btn-row" style="margin-top:8px">\n'
        f'          <a class="cta" rel="noopener" href="{WHATS}">Garantir minha data</a>\n'
        '        </div>\n'
        '      </div>\n'
        '      <div class="hero-detail-media">\n'
        f'        <img class="hero-detail-img" src="/img/{p["img"]}.webp" alt="{esc(p["name"])}" fetchpriority="high" decoding="async" width="1200" height="520">\n'
        '      </div>\n'
        '    </div>\n'
        '  </section>\n'
        '  <section class="detail-body">\n'
        f'    <div class="points-grid">{points_html}</div>\n'
        + catalog_html
        + faq_html
        + '  </section>\n'
        '</main>\n'
    )


def main():
    org = {
        "@type": "LocalBusiness",
        "@id": SITE + "/#empresa",
        "name": "Aura Produções e Eventos",
        "url": SITE + "/",
        "telephone": "+55 21 96613-7637",
        "image": SITE + "/og-image.jpg",
        "address": {"@type": "PostalAddress", "addressRegion": "RJ", "addressCountry": "BR"},
        "areaServed": {"@type": "State", "name": "Rio de Janeiro"},
    }

    home_ld = dict(
        {"@context": "https://schema.org"},
        **org,
        description=HOME_DESC,
        hasOfferCatalog={
            "@type": "OfferCatalog",
            "name": "Serviços para eventos",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": p['name'], "url": f"{SITE}/{p['slug']}"}}
                for p in PAGES
            ],
        },
    )
    (ROOT / 'index.html').write_text(
        document(HOME_TITLE, HOME_DESC, SITE + '/', SITE + '/og-image.jpg', home_ld, None, render_home()),
        encoding='utf-8',
    )

    for p in PAGES:
        url = f"{SITE}/{p['slug']}"
        graph = [
            {
                "@type": "Service",
                "name": p['name'],
                "serviceType": p['name'],
                "description": p['desc'],
                "url": url,
                "image": f"{SITE}/img/{p['img']}.webp",
                "provider": {"@id": SITE + "/#empresa"},
                "areaServed": {"@type": "State", "name": "Rio de Janeiro"},
            },
            org,
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
                    {"@type": "ListItem", "position": 2, "name": p['name'], "item": url},
                ],
            },
        ]
        if p.get('faq'):
            graph.append({
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": f['q'],
                        "acceptedAnswer": {"@type": "Answer", "text": f['a']},
                    }
                    for f in p['faq']
                ],
            })
        ld = {"@context": "https://schema.org", "@graph": graph}
        out = document(p['title'], p['desc'], url, f"{SITE}/img/{p['img']}.webp", ld, p['slug'], render_service(p))
        (ROOT / f"{p['slug']}.html").write_text(out, encoding='utf-8')

    print('ok:', ', '.join(p['slug'] for p in PAGES))


if __name__ == '__main__':
    main()
