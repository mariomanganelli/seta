"""Generate the static website in the project root from content/products.json."""
from pathlib import Path
from html import escape as e
from urllib.parse import quote
import json

ROOT=Path(__file__).resolve().parents[1]
products=json.loads((ROOT/'content/products.json').read_text(encoding='utf-8'))
by_slug={p['slug']:p for p in products}
(ROOT/'prodotti').mkdir(exist_ok=True)
NAV=[('prodotti.html','Prodotti'),('lavorazioni.html','Lavorazioni'),('storia.html','Storia'),('gallery.html','Gallery'),('contatti.html','Contatti')]

# Temporary navigation for comparing homepage layouts.
SHOW_HOMEPAGE_SWITCHER = True
HOMEPAGE_VERSIONS = (
    ('index.html', 'Vers. 1'),
    ('home-atlante.html', 'Vers. 2'),
    ('home-produzione.html', 'Vers. 3'),
    ('home-contract.html', 'Vers. 4'),
)


def homepage_switcher(prefix, path):
    if not SHOW_HOMEPAGE_SWITCHER:
        return ''
    links = []
    for filename, label in HOMEPAGE_VERSIONS:
        active = ' aria-current="page"' if filename == path else ''
        links.append(f'<a href="{prefix}{filename}"{active}>{label}</a>')
    return (
        '<nav class="homepage-switcher" aria-label="Versioni della homepage">'
        '<span>Homepage</span>' + ''.join(links) + '</nav>'
    )


def img(p, prefix='', index=0, cls='', lazy=True):
    if not p['images']: return '<div class="photo-pending"><span class="pending-name">Mimosa</span><span>Immagini in preparazione</span></div>'
    im=p['images'][index]
    return f'<img class="{cls}" src="{prefix}{im["large"]}" srcset="{prefix}{im["thumb"]} 600w, {prefix}{im["large"]} 1440w" sizes="(max-width: 700px) 90vw, 48vw" alt="{e(p["name"])} — vista {index+1}" {"loading=lazy" if lazy else "fetchpriority=high"} decoding="async" width="1000" height="1200">'

def card(p,prefix=''):
    return f'<article class="product-card" data-category="{p["category"]}" data-name="{e(p["name"].lower())}"><a href="{prefix}prodotti/{p["slug"]}.html" aria-label="Scopri {e(p["name"])}"><div class="product-image">{img(p,prefix)}<span class="card-open" aria-hidden="true">↗</span></div><div class="card-caption"><h3>{e(p["name"])}</h3><span>{p["category"]}</span></div></a></article>'

def cta(prefix=''):
    return f'<section class="project-cta"><div><p class="eyebrow">DALL’IDEA ALLA MATERIA</p><h2>Diamo forma al<br>tuo prossimo progetto.</h2></div><a class="button button-light" href="{prefix}contatti.html">Parliamone <span>↗</span></a></section>'

def page(title, body, current='', prefix='', description='', *, path='', extra_head=''):
    nav=''.join(f'<a href="{prefix}{url}" {"aria-current=page" if url==current else ""}>{label}</a>' for url,label in NAV)
    return f'''<!doctype html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)} | SETA</title><meta name="description" content="{e(description or 'SETA: sedie, poltrone e lavorazioni del legno. Scopri i modelli e la storia della nostra azienda a Manzano.')}" ><meta name="theme-color" content="#f7f6f1"><link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}assets/styles.css">{extra_head}<script src="{prefix}assets/site.js" defer></script></head>
<body><a class="skip-link" href="#main">Vai al contenuto</a>{homepage_switcher(prefix, path)}<header class="site-header"><a class="brand" href="{prefix}index.html" aria-label="SETA — Homepage">SETA<span class="brand-dot">.</span><small>SEDIE E LAVORAZIONI</small></a><button class="menu-toggle" aria-expanded="false" aria-controls="main-nav"><span>Menu</span><i aria-hidden="true"></i></button><nav id="main-nav" aria-label="Navigazione principale">{nav}<a class="nav-project" href="{prefix}contatti.html">Hai un progetto? <span>↗</span></a></nav></header>
<main id="main">{body}</main>
<footer class="site-footer"><div class="footer-top"><a class="brand" href="{prefix}index.html">SETA<span class="brand-dot">.</span><small>SEDIE E LAVORAZIONI</small></a><p>Il sapere del legno.<br>La cura di ogni forma.</p><div><span class="eyebrow">DOVE SIAMO</span><p>Via Leonardo da Vinci, 7<br>33044 Manzano (UD), Italia</p></div><div><span class="eyebrow">RESTIAMO IN CONTATTO</span><a href="mailto:segreteria@setasedie.it">segreteria@setasedie.it ↗</a><a href="tel:+390432750757">+39 0432 750757</a></div></div><div class="footer-bottom"><span>© 2026 S.E.T.A. S.r.l. · Società Elementi Torniti ed Affini</span><a href="{prefix}informazioni.html">Informazioni sul sito</a><a href="#main">Torna su ↑</a></div></footer>
<dialog class="lightbox" aria-label="Vista ingrandita del prodotto"><button class="lightbox-close" aria-label="Chiudi immagine">Chiudi ×</button><button class="lightbox-prev" aria-label="Immagine precedente">←</button><figure><img alt=""><figcaption></figcaption></figure><button class="lightbox-next" aria-label="Immagine successiva">→</button></dialog>
</body></html>'''

def write(path, title, body, current='', prefix='', description='', *, extra_head=''):
    html = page(title, body, current, prefix, description, path=path, extra_head=extra_head)
    (ROOT / path).write_text(html, encoding='utf-8')

hero=by_slug['datura']
heritage_product=by_slug['fresia']
heritage_image=next((i for i, photo in enumerate(heritage_product['images'])
                     if photo['source'] == 'Fresia_DSC1496.png'), 0)
featured=''.join(card(by_slug[s]) for s in ['primula','datura','achillea'])
home_copy = '''<div class="hero-copy"><p class="eyebrow"><span class="tiny-line"></span> MANZANO, DAL 1966</p><h1>Il legno<br>prende <em>forma.</em></h1><p class="hero-description">Sedie, poltrone e lavorazioni del legno.<br>Una storia di materia, esperienza e cura.</p><a class="button" href="prodotti.html">Esplora la collezione <span>↗</span></a><a class="hero-story" href="storia.html">Le nostre radici <span>→</span></a></div>'''
home_stage = f'''<div class="hero-stage"><div class="hero-circle"></div><span class="stage-label">MATERIA NATURALE, FORME DA VIVERE</span><a href="prodotti/datura.html" class="hero-product" aria-label="Scopri Datura">{img(hero,index=1,cls='hero-chair',lazy=False)}</a><div class="stage-caption"><div><span class="eyebrow">IN COLLEZIONE</span><a href="prodotti/datura.html">Datura <span>↗</span></a></div><span class="stage-index">LEGNO A VISTA</span></div></div>'''
home_sections = f'''
<div class="intro-strip"><p>Il sapere artigiano.<br><strong>Uno sguardo contemporaneo.</strong></p><p>A Manzano, nel cuore del distretto della sedia, trasformiamo il legno in sedute e soluzioni per l’arredo.</p><a href="lavorazioni.html" class="text-link">Scopri cosa facciamo ↗</a></div>
<section class="section"><div class="section-heading"><div><p class="eyebrow">LA COLLEZIONE</p><h2>Un carattere, <em>ogni seduta.</em></h2></div><a class="text-link" href="prodotti.html">Tutti i prodotti <span>↗</span></a></div><div class="product-grid featured-grid">{featured}</div></section>
<section class="heritage"><div class="heritage-visual"><span class="heritage-year">1966</span>{img(heritage_product,index=heritage_image,cls='heritage-chair')}<span class="visual-note">LA MATERIA, AL CENTRO.</span></div><div class="heritage-copy"><p class="eyebrow">LE NOSTRE RADICI</p><h2>Una storia scritta<br><em>nel legno.</em></h2><p>Da una piccola torneria a una realtà produttiva integrata. La nostra storia nasce a Case di Manzano e cresce, lavorazione dopo lavorazione, insieme alla cultura della sedia.</p><a class="text-link" href="storia.html">Conosci SETA <span>↗</span></a></div></section>
<section class="section process-teaser"><div class="section-heading"><div><p class="eyebrow">OLTRE LA SEDUTA</p><h2>Dal legno al <em>tuo progetto.</em></h2></div><p class="section-intro">Elementi grezzi, semilavorati e arredi finiti.<br>Competenze che accompagnano ogni fase.</p></div><a class="service-row" href="lavorazioni.html#lavorazioni"><span class="row-number">01</span><h3>Lavorazione del legno</h3><p>Essiccazione, tornitura, fresatura e molto altro.</p><span>↗</span></a><a class="service-row" href="lavorazioni.html#forniture"><span class="row-number">02</span><h3>Semilavorati e forniture</h3><p>Dal singolo elemento al prodotto assemblato.</p><span>↗</span></a><a class="service-row" href="lavorazioni.html#progetto"><span class="row-number">03</span><h3>Prodotti su specifica</h3><p>Supporto tecnico e sviluppo delle richieste del cliente.</p><span>↗</span></a></section>{cta()}'''
write(
    'index.html',
    'Sedie e lavorazioni del legno, dal 1966',
    f'<section class="hero">{home_copy}{home_stage}</section>{home_sections}',
)

production_photos = (
    ('azienda-lavorazione.webp', 'Lavorazione di una tavola di legno', 1920, 1440),
    ('azienda-reparto.webp', 'Reparto produttivo con macchinari e componenti in legno', 1920, 1080),
    ('azienda-magazzino.webp', 'Magazzino con telai di sedie e cataste di legname', 1450, 816),
)
production_slides = []
production_buttons = []
for index, (filename, description, width, height) in enumerate(production_photos):
    active_class = ' is-current' if index == 0 else ''
    visible = str(index == 0).lower()
    priority = 'high' if index == 0 else 'low'
    production_slides.append(
        f'<div class="production-slide{active_class}" aria-hidden="{str(index != 0).lower()}">'
        f'<img src="assets/images/{filename}" alt="{e(description)}" width="{width}" '
        f'height="{height}" decoding="async" fetchpriority="{priority}"></div>'
    )
    production_buttons.append(
        f'<button class="production-dot" type="button" data-slide="{index}" '
        f'aria-label="Foto {index + 1}: {e(description)}" aria-pressed="{visible}">'
        '<span aria-hidden="true"></span></button>'
    )

def render_production_hero(copy):
    return f"""
<section class="production-hero" aria-labelledby="production-title">
  <div class="production-photos" role="group" aria-label="Fotografie della produzione SETA">
    {''.join(production_slides)}
  </div>
  {copy}
  <div class="production-controls" role="group" aria-label="Comandi del carosello" hidden>
    <button class="production-toggle" type="button" aria-label="Metti in pausa il carosello" title="Pausa">
      <span aria-hidden="true">Ⅱ</span>
    </button>
    {''.join(production_buttons)}
  </div>
</section>
"""

write(
    'home-produzione.html',
    'Sedie e lavorazioni del legno · Produzione',
    render_production_hero(home_copy.replace('<h1>', '<h1 id="production-title">', 1)) + home_sections,
    extra_head='<link rel="stylesheet" href="assets/home-produzione.css">',
)


contract_featured = ''.join(card(by_slug[slug]) for slug in ('dalia', 'datura-imbottita', 'sambuco'))
contract_contact = 'contatti.html?oggetto=' + quote('Progetto su specifica') + '#contact-form'
contract_home = f"""
<div class="contract-home">
  <section class="contract-hero" aria-labelledby="contract-title">
    <div class="contract-lead">
      <h1 id="contract-title">Sedute in legno<br>per il <em>contract</em></h1>
      <div class="contract-intro">
        <p>Dal tronco alla seduta finita, anche imbottita. Produzione a Manzano per progetti alberghieri, ristorazione e settore navale.</p>
        <a class="button" href="{contract_contact}">Parlaci del tuo progetto <span aria-hidden="true">↗</span></a>
      </div>
    </div>
    <div class="contract-diptych">
      <img src="assets/images/azienda-lavorazione.webp" width="1920" height="1440" alt="Lavorazione di una tavola di legno in SETA" fetchpriority="high" decoding="async">
      <img src="assets/images/azienda-imbottiture.webp" width="774" height="415" alt="Imbottiture per sedute in diversi colori" decoding="async">
    </div>
  </section>
  <section class="contract-section contract-production" aria-labelledby="contract-production">
    <img src="assets/images/azienda-componenti.webp" width="1050" height="788" alt="Elementi in legno lavorati da SETA" loading="lazy" decoding="async">
    <div>
      <h2 id="contract-production">Dal tronco<br>alla seduta.</h2>
      <p>Seguiamo l’intero ciclo produttivo, dalla preparazione del legno alla seduta finita. Forniamo anche elementi grezzi essiccati, semilavorati e prodotti semi-assemblati.</p>
      <a class="text-link" href="lavorazioni.html">Scopri le lavorazioni <span aria-hidden="true">↗</span></a>
    </div>
  </section>
  <section class="contract-section contract-collection" aria-labelledby="contract-collection">
    <div class="contract-heading">
      <div>
        <h2 id="contract-collection">Collezione StarSeduti</h2>
        <p>Sedute a catalogo da personalizzare per il tuo progetto.</p>
      </div>
      <a class="text-link" href="prodotti.html">Esplora la collezione <span aria-hidden="true">↗</span></a>
    </div>
    <div class="product-grid featured-grid">{contract_featured}</div>
  </section>
  <section class="contract-section contract-contact">
    <div>
      <h2>Hai un progetto?</h2>
      <p>Raccontaci le esigenze della tua fornitura. Possiamo partire da un modello StarSeduti o valutare una seduta su specifica.</p>
    </div>
    <a class="button button-light" href="{contract_contact}">Contatta SETA <span aria-hidden="true">↗</span></a>
  </section>
</div>
"""
write(
    'home-contract.html',
    'Sedute in legno per il contract',
    contract_home,
    description='SETA, partner produttivo a Manzano per sedute in legno e imbottite. Produzione per alberghi, ristorazione e settore navale. Scopri la collezione StarSeduti.',
    extra_head='<link rel="stylesheet" href="assets/home-contract.css">',
)


def home_plate(slug):
    product = by_slug[slug]
    return f'<a class="home-plate" href="prodotti/{slug}.html"><div class="plate-stage">{img(product)}</div><span>{e(product["name"])} <span aria-hidden="true">↗</span></span></a>'


hero_views = [
    (2, "Tre quarti", "Sedia Datura in legno, vista di tre quarti"),
    (1, "Fronte", "Sedia Datura in legno, vista frontale"),
    (3, "Profilo", "Sedia Datura in legno, vista di profilo"),
    (4, "Retro", "Sedia Datura in legno, vista posteriore"),
]
hero_controls = ''.join(
    f'<button type="button" data-view="assets/images/datura-atlante-{n}.webp" '
    f'data-alt="{alt}" aria-pressed="{str(n == 2).lower()}">{label}</button>'
    for n, label, alt in hero_views
)
atlante_home = f"""
<div class="atlas-home">
<section class="atlas-hero">
  <div class="atlas-copy">
    <h1>Sedute<br> in legno</h1>
    <p class="atlas-lead">Sedie, poltrone e lavorazioni del legno. A Manzano, dal 1966.</p>
    <a class="button" href="prodotti.html">Esplora la collezione <span aria-hidden="true">↗</span></a>
  </div>
  <figure class="atlas-figure">
    <div class="atlas-stage">
      <img id="atlas-chair" src="assets/images/datura-atlante-2.webp" width="1106" height="1560"
           alt="Sedia Datura in legno, vista di tre quarti" fetchpriority="high">
    </div>
    <figcaption>
      <a href="prodotti/datura.html">Datura <span aria-hidden="true">↗</span></a>
      <div class="atlas-views" hidden role="group" aria-label="Prospettive della sedia Datura">{hero_controls}</div>
    </figcaption>
  </figure>
</section>
<section class="atlas-collection">
  <div class="section-heading">
    <div><h2>La collezione SETA</h2><p>Legno a vista, sedute imbottite e poltrone. Esplora le forme del catalogo.</p></div>
    <a class="text-link" href="prodotti.html">Tutti i modelli <span aria-hidden="true">↗</span></a>
  </div>
  <div class="atlas-plates">{''.join(home_plate(slug) for slug in ('achillea', 'silene', 'primula'))}</div>
</section>
<section class="atlas-work">
  <div class="atlas-work-copy">
    <h2>Lavorazioni del legno</h2>
    <p>Dalla tornitura dei singoli elementi agli arredi finiti, sviluppiamo lavorazioni e forniture su specifiche del cliente.</p>
    <div class="atlas-services">
      <a href="lavorazioni.html#lavorazioni">Lavorazioni <span aria-hidden="true">↗</span></a>
      <a href="lavorazioni.html#forniture">Semilavorati e forniture <span aria-hidden="true">↗</span></a>
      <a href="lavorazioni.html#progetto">Prodotti su specifica <span aria-hidden="true">↗</span></a>
    </div>
  </div>
  <figure class="atlas-work-photo">
    {img(by_slug['datura'], index=2)}
    <figcaption>Datura, vista di profilo.</figcaption>
  </figure>
</section>
<section class="atlas-story">
  <div class="atlas-story-photo">{img(heritage_product, index=heritage_image)}</div>
  <div class="atlas-story-copy">
    <h2>Dal 1966, a Manzano</h2>
    <p>SETA nasce a Case di Manzano come torneria per conto terzi. Negli anni aggiunge nuove lavorazioni e arriva a fornire semilavorati e arredi finiti.</p>
    <a class="text-link" href="storia.html">La storia di SETA <span aria-hidden="true">↗</span></a>
  </div>
</section>
<section class="atlas-gallery">
  <div class="section-heading"><div><h2>Gallery fotografica</h2><p>Ogni modello da più prospettive.</p></div><a class="text-link" href="gallery.html">Apri la gallery <span aria-hidden="true">↗</span></a></div>
  <div class="atlas-gallery-images">{''.join(home_plate(slug) for slug in ('artemisia', 'fresia-imbottita', 'calendula-poltrona'))}</div>
</section>
<section class="atlas-contact">
  <div><h2>Parliamo del progetto</h2><p>Richiedi informazioni su modelli, lavorazioni e forniture.</p></div>
  <a class="button" href="contatti.html">Contatta SETA <span aria-hidden="true">↗</span></a>
</section>
</div>
"""
write(
    'home-atlante.html',
    'Sedie e lavorazioni del legno · Atlante',
    atlante_home,
    extra_head='<link rel="stylesheet" href="assets/home-atlante.css">',
)

catalog=f'''<section class="page-heading"><p class="eyebrow">FORME, MATERIALI, PERSONALITÀ</p><div class="heading-split"><h1>La nostra <em>collezione.</em></h1><p>Un insieme di forme da esplorare.<br>Scegli una seduta, scopri i suoi dettagli.</p></div></section><section class="section catalog-section" aria-label="Catalogo prodotti"><div class="catalog-toolbar"><div class="filter-tabs" aria-label="Filtra per tipologia">{''.join(f'<button data-filter="{cat}" aria-pressed="{str(cat=="Tutti").lower()}">{cat}</button>' for cat in ['Tutti','Sedie','Poltrone','Pouf'])}</div><label class="search-field"><span aria-hidden="true">⌕</span><span class="sr-only">Cerca un prodotto</span><input id="product-search" type="search" placeholder="Cerca un modello" autocomplete="off"></label></div><p class="result-count" role="status" aria-live="polite">{len(products)} modelli</p><div class="product-grid catalog-grid">{''.join(card(p) for p in products)}</div><div class="empty-state" hidden><h2>Nessun modello trovato.</h2><p>Prova un altro nome oppure modifica i filtri.</p><button class="text-link" id="reset-filters">Mostra tutti i prodotti ↗</button></div><p class="catalog-note">Le immagini presentano le configurazioni fotografate. Per dimensioni, finiture e disponibilità, contattaci.</p></section>{cta()}'''
write('prodotti.html','Prodotti',catalog,'prodotti.html')

for p in products:
    thumbnails=''.join(f'<button class="product-thumbnail" data-image="{i}" aria-label="Mostra {e(p["name"])} vista {i+1}" aria-pressed="{str(i==0).lower()}"><img src="../{im["thumb"]}" alt="" width="80" height="90"></button>' for i,im in enumerate(p['images']))
    image= f'<button class="detail-zoom" aria-label="Ingrandisci {e(p["name"])}" data-detail-zoom>{img(p,"../",lazy=False)}<span class="zoom-label">Ingrandisci <span>＋</span></span></button>' if p['images'] else img(p)
    related=[x for x in products if x['slug']!=p['slug'] and x['category']==p['category'] and x['images']][:3]
    data=json.dumps({'name':p['name'],'images':[{'src':'../'+im['large'],'alt':f'{p["name"]} — vista {i+1}'} for i,im in enumerate(p['images'])]},ensure_ascii=False).replace('</',r'<\/')
    body=f'''<div class="breadcrumbs"><a href="../index.html">Home</a><span>/</span><a href="../prodotti.html">Prodotti</a><span>/</span><span>{e(p['name'])}</span></div><section class="product-detail"><div class="detail-photos"><div class="detail-stage">{image}</div><div class="product-thumbnails" aria-label="Viste del prodotto">{thumbnails}</div></div><div class="detail-copy"><p class="eyebrow">COLLEZIONE SETA · {p['category'].upper()}</p><h1>{e(p['name'])}</h1><p class="detail-description">{e(p['description'])}</p><dl class="product-specs"><div><dt>Tipologia</dt><dd>{p['category']}</dd></div><div><dt>Configurazione</dt><dd>Come da immagini</dd></div><div><dt>Informazioni tecniche</dt><dd>Disponibili su richiesta</dd></div></dl><a class="button" href="../contatti.html?prodotto={quote(p['name'])}">Richiedi informazioni <span>↗</span></a><p class="detail-note">Parliamo di misure, finiture e delle esigenze del tuo progetto.</p><a href="../prodotti.html" class="text-link">← Torna alla collezione</a></div></section><script type="application/json" id="product-data">{data}</script><section class="section related"><div class="section-heading"><div><p class="eyebrow">CONTINUA A ESPLORARE</p><h2>Altre <em>forme da scoprire.</em></h2></div></div><div class="product-grid featured-grid">{''.join(card(x,'../') for x in related)}</div></section>{cta('../')}'''
    write(f'prodotti/{p["slug"]}.html',p['name'],body,'prodotti.html','../',f'{p["name"]} — {p["description"]} Scopri le fotografie e richiedi informazioni a SETA.')

services=[('Essiccazione','Preparazione degli elementi in legno per le successive lavorazioni.'),('Tornitura','Lavorazione degli elementi e definizione dei profili.'),('Fresatura e foratura','Lavorazioni per la geometria dei componenti e i punti di unione.'),('Pantografatura','Lavorazione dei profili secondo il disegno richiesto.'),('Piallatura','Preparazione delle superfici e degli spessori.'),('Levigatura','Cura della superficie prima delle fasi di finitura.')]
work=f'''<section class="page-heading"><p class="eyebrow">COMPETENZE CHE PRENDONO FORMA</p><div class="heading-split"><h1>Il saper fare,<br><em>in ogni fase.</em></h1><p>Una filiera che parte dal legno e arriva all’arredo, con lavorazioni e forniture su specifiche del committente.</p></div></section><section class="work-intro"><figure class="work-image work-image--azienda"><img src="assets/images/azienda-magazzino.webp" alt="Magazzino SETA con cataste di legname ai lati della corsia" width="1450" height="816" loading="lazy" decoding="async"></figure><div><p class="eyebrow">UN PARTNER PRODUTTIVO</p><h2>La tua idea.<br>La nostra <em>esperienza.</em></h2><p>Lavorazioni interne e supporto tecnico accompagnano lo sviluppo del prodotto. Dalla scelta della fornitura alla definizione dei dettagli, costruiamo il percorso a partire dalle richieste del cliente.</p><a href="contatti.html?oggetto=Lavorazioni" class="text-link">Raccontaci il tuo progetto ↗</a></div></section><section class="section" id="lavorazioni"><div class="section-heading"><div><p class="eyebrow">LE LAVORAZIONI</p><h2>Conoscere la materia.<br><em>Curare la forma.</em></h2></div></div><div class="services-grid">{''.join(f'<article class="service-item"><span class="eyebrow">0{i+1}</span><h3>{name}</h3><p>{desc}</p></article>' for i,(name,desc) in enumerate(services))}</div></section>
<section class="section company-photos" aria-labelledby="foto-lavorazioni">
  <div class="section-heading"><div><p class="eyebrow">IN AZIENDA</p><h2 id="foto-lavorazioni">Dalla materia <em>alla seduta.</em></h2></div></div>
  <div class="company-photos-grid"><figure><img src="assets/images/azienda-tronchi.webp" alt="Tronchi accatastati nel piazzale" width="1050" height="788" loading="lazy" decoding="async"><figcaption>Tronchi nel piazzale</figcaption></figure><figure><img src="assets/images/azienda-componenti.webp" alt="Componenti in legno impilati, con fori e bordi arrotondati" width="1050" height="788" loading="lazy" decoding="async"><figcaption>Componenti in legno</figcaption></figure><figure><img src="assets/images/azienda-imbottiture.webp" alt="Sedute imbottite in diversi colori disposte una accanto all’altra" width="774" height="415" loading="lazy" decoding="async"><figcaption>Sedute imbottite</figcaption></figure></div>
</section>
<section class="supply-section section" id="forniture"><p class="eyebrow">LE FORNITURE</p><h2>Il punto giusto<br>del tuo <em>percorso produttivo.</em></h2><div class="supply-steps">{''.join(f'<div><span>0{i+1}</span><h3>{name}</h3><p>{desc}</p></div>' for i,(name,desc) in enumerate([('Elementi grezzi','Elementi grezzi essiccati.'),('Semilavorati','Componenti per le fasi successive.'),('Assemblati','Arredi assemblati o semi-assemblati.'),('Prodotti finiti','Verniciati, tappezzati e imballati.')]))}</div></section><section class="section project-section" id="progetto"><p class="eyebrow">LAVORARE INSIEME</p><h2>Ogni progetto parte<br>da una <em>conversazione.</em></h2><p>Condividi disegni, quantità ed esigenze. Il nostro ufficio tecnico ti aiuta a individuare le soluzioni da sviluppare.</p><a class="button" href="contatti.html?oggetto=Progetto%20su%20specifica">Contatta SETA <span>↗</span></a></section>'''
write('lavorazioni.html','Lavorazioni e forniture',work,'lavorazioni.html')

history=f'''<section class="history-hero"><div><p class="eyebrow">LE NOSTRE RADICI</p><h1>Una storia<br>che parte<br><em>dal legno.</em></h1><p>Manzano, Friuli Venezia Giulia.<br>È qui che prende forma il nostro percorso.</p></div><div class="history-year">1966<span>L’INIZIO DI UNA STORIA</span></div></section><section class="section history-intro"><p class="eyebrow">S.E.T.A. · SOCIETÀ ELEMENTI TORNITI ED AFFINI</p><h2>Dalla torneria alla seduta.<br><em>La stessa attenzione alla materia.</em></h2><p>Nata a Case di Manzano, SETA cresce nel distretto della sedia. Alle origini, la tornitura per conto terzi. Poi nuovi impianti, competenze e lavorazioni: un percorso che porta dal tronco all’arredo.</p>
<figure class="company-site-photo"><img src="assets/images/azienda-stabilimento.webp" alt="Vista dello stabilimento SETA oltre i campi, con le montagne sullo sfondo" width="1600" height="1067" loading="lazy" decoding="async"><figcaption>Lo stabilimento SETA a Manzano.</figcaption></figure>
</section><section class="section timeline" aria-label="Le tappe della storia">{''.join(f'<article><span class="timeline-date">{date}</span><div><h3>{title}</h3><p>{copy}</p></div></article>' for date,title,copy in [('1966','Una piccola torneria','A Case di Manzano nasce SETA, inizialmente dedicata alla tornitura del legno per conto terzi.'),('1976','Nuovi spazi, nuove possibilità','L’acquisizione dello stabilimento amplia le lavorazioni con piallatura, fresatura e levigatura.'),('Anni ’80','Una filiera più integrata','Entrano nel ciclo produttivo i forni di essiccazione. Gli scarti delle lavorazioni alimentano il sistema di produzione di acqua calda.'),('Anni ’90','Verso il prodotto assemblato','Le forniture si estendono a prodotti assemblati e semi-assemblati su specifiche del cliente.'),('Oggi','Dalla materia al progetto','Un percorso produttivo che comprende semilavorati e arredi finiti, con il supporto tecnico al committente.')])}</section><section class="history-closing"><blockquote>La forma cambia.<br>La cura <em>rimane.</em></blockquote><a class="text-link" href="prodotti.html">Esplora la collezione ↗</a></section>{cta()}'''
write('storia.html','Storia e origini',history,'storia.html')

gallery_items=[]
for p in products:
    for i,im in enumerate(p['images']):
        gallery_items.append(f'<figure class="gallery-item" data-model="{p["slug"]}"><button class="gallery-open" data-large="{im["large"]}" data-alt="{e(p["name"])} — vista {i+1}" aria-label="Ingrandisci {e(p["name"])} vista {i+1}"><img src="{im["thumb"]}" alt="{e(p["name"])} — vista {i+1}" loading="lazy" width="600" height="700"><span aria-hidden="true">＋</span></button><figcaption><a href="prodotti/{p["slug"]}.html">{e(p["name"])} ↗</a><span>Vista {i+1:02}</span></figcaption></figure>')
gallery=f'''<section class="page-heading"><p class="eyebrow">UNO SGUARDO DA VICINO</p><div class="heading-split"><h1>Forme e <em>dettagli.</em></h1><p>La collezione attraverso le sue prospettive.<br>Apri una fotografia per osservarla da vicino.</p></div></section><section class="section gallery-section"><div class="gallery-toolbar"><span class="eyebrow">L’ARCHIVIO FOTOGRAFICO</span><label>Modello <select id="gallery-model"><option value="all">Tutti i modelli</option>{''.join(f'<option value="{p["slug"]}">{e(p["name"])}</option>' for p in products if p['images'])}</select></label></div><p class="gallery-count result-count" aria-live="polite"></p><div class="gallery-grid">{''.join(gallery_items)}</div><button class="button button-outline load-gallery" hidden>Mostra altre fotografie <span>↓</span></button></section>{cta()}'''
write('gallery.html','Gallery fotografica',gallery,'gallery.html')

contact=f'''<section class="page-heading"><p class="eyebrow">METTIAMOCI IN CONTATTO</p><div class="heading-split"><h1>Il prossimo progetto<br>comincia <em>qui.</em></h1><p>Un prodotto, una lavorazione, un’idea.<br>Raccontaci di cosa hai bisogno.</p></div></section><section class="section contact-layout"><div class="contact-info"><p class="eyebrow">S.E.T.A. S.R.L.</p><div class="contact-block"><h2>Vieni a trovarci.</h2><p>Via Leonardo da Vinci, 7<br>33044 Manzano (UD)<br>Friuli Venezia Giulia, Italia</p><a class="text-link" href="https://www.google.com/maps/search/?api=1&query=SETA+Via+Leonardo+da+Vinci+7+Manzano" target="_blank" rel="noopener">Apri la mappa ↗</a></div><div class="contact-block"><h2>Parliamone.</h2><a href="mailto:segreteria@setasedie.it">segreteria@setasedie.it ↗</a><a href="tel:+390432750757">+39 0432 750757</a></div><div class="location-art"><span>MANZANO</span><span>Friuli Venezia Giulia · Italia</span><div class="location-dot"></div></div></div><div class="contact-form-wrap"><h2>Raccontaci la tua idea.</h2><p>Compila i campi per preparare un’email da inviare a SETA con il tuo programma di posta.</p><form id="contact-form"><div class="form-two"><label>Nome e cognome <span>*</span><input name="nome" autocomplete="name" required maxlength="120"></label><label>Azienda<input name="azienda" autocomplete="organization" maxlength="160"></label></div><div class="form-two"><label>Email <span>*</span><input type="email" name="email" autocomplete="email" required maxlength="200"></label><label>Telefono<input type="tel" name="telefono" autocomplete="tel" maxlength="60"></label></div><label>Di cosa vuoi parlare?<select name="oggetto"><option>Informazioni sui prodotti</option><option>Lavorazioni</option><option>Progetto su specifica</option><option>Altro</option></select></label><label>Prodotto di interesse<select name="prodotto" id="contact-product"><option value="">Nessun modello specifico</option>{''.join(f'<option>{e(p["name"])}</option>' for p in products)}</select></label><label>Il tuo messaggio <span>*</span><textarea name="messaggio" rows="5" required maxlength="4000" placeholder="Raccontaci il progetto, le quantità o le informazioni che cerchi."></textarea></label><p class="form-note">I dati restano nel browser fino all’apertura del programma email. L’invio avviene solo quando confermi dalla tua posta.</p><button class="button" type="submit">Prepara l’email <span>↗</span></button></form><div class="email-result" hidden role="status"><h3>La tua email è pronta.</h3><p>Aprila nel programma di posta e conferma l’invio. Se preferisci, copia il testo e scrivi a segreteria@setasedie.it.</p><textarea id="email-preview" aria-label="Testo dell’email preparata" readonly rows="9"></textarea><div class="email-actions"><a class="button" id="open-email">Apri l’email ↗</a><button class="text-link" id="copy-email">Copia il testo</button></div><p id="copy-status" aria-live="polite"></p></div></div></section>'''
write('contatti.html','Contatti',contact,'contatti.html')

info='''<section class="page-heading"><p class="eyebrow">INFORMAZIONI SUL SITO</p><h1>Una visita <em>essenziale.</em></h1></section><section class="section reading-width"><h2>Fotografie e prodotti</h2><p>Le fotografie mostrano le configurazioni presenti nell’archivio aziendale. Nomi e varianti seguono la nomenclatura delle immagini. Misure, materiali specifici, finiture, disponibilità e condizioni commerciali vanno richiesti a SETA.</p><h2>Contatti</h2><p>Il modulo prepara un messaggio nel browser e permette di aprirlo nel programma email. Non invia richieste a un server e non salva i dati inseriti. Puoi anche scrivere direttamente a <a href="mailto:segreteria@setasedie.it">segreteria@setasedie.it</a>.</p><h2>Risorse esterne</h2><p>Questo sito non carica servizi di analisi, caratteri o mappe esterni. Il collegamento alla mappa apre Google Maps in una nuova scheda, soggetta alle condizioni del relativo servizio.</p><h2>Contenuti aziendali</h2><p>Storia e lavorazioni sono rielaborate dalle pagine <a href="https://www.setasedie.it/storia/" target="_blank" rel="noopener">Storia ed origini</a> e <a href="https://www.setasedie.it/prodotti-e-servizi-offerti/" target="_blank" rel="noopener">Servizi Offerti</a> del sito SETA. I recapiti fanno riferimento alla <a href="https://greencluster.it/s-e-t-a-s-r-l-societa-elementi-torniti-ed-affini/" target="_blank" rel="noopener">scheda aziendale Green Cluster</a>.</p></section>'''
write('informazioni.html','Informazioni sul sito',info)
write('404.html','Pagina non trovata','<section class="page-heading not-found"><p class="eyebrow">404</p><h1>Prendiamo<br>un’altra <em>direzione.</em></h1><p>Questa pagina non è disponibile.</p><a class="button" href="index.html">Torna alla homepage ↗</a></section>')
print(f'Generated {len(products)+7+len(HOMEPAGE_VERSIONS)} HTML pages in {ROOT}')

