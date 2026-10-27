"""Prepare web-sized copies; the supplied photographs are never modified."""
from pathlib import Path
from PIL import Image, ImageOps
import re, json, unicodedata

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'Starseduti-pictures'
OUT = ROOT / 'assets' / 'images'
OUT.mkdir(parents=True, exist_ok=True)
(ROOT / 'content').mkdir(exist_ok=True)

def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).strip('-')

names = {'LantanaWoodAlta':'Lantana Wood Alta', 'Artemisia_impilabile_scontorno':'Artemisia',
         'Dalia_imbottita':'Dalia Imbottita', 'CameliaPouf':'Camelia Pouf', 'Camelia-Sister':'Camelia Sister',
         'Fresia_Legno':'Fresia Legno', 'Fresia_NEW':'Fresia New', 'Gerbera_P':'Gerbera P',
         'Datura Imb':'Datura Imbottita', 'IRIS':'Iris'}
groups = {}
for p in sorted(SOURCE.iterdir()):
    if p.suffix.lower() not in ('.png','.jpg','.jpeg','.tif','.tiff'): continue
    name = re.sub(r'^\d+\s*','',p.stem)
    name = re.split(r'[_ ]?(?:DSC|DEF)|[_ ](?:0[1-4]|Front|Back|Persp|Prova)$', name, flags=re.I)[0].strip(' _-')
    name = names.get(name,name)
    groups.setdefault(name, []).append(p)

descriptions = {
 'Primula': 'Un profilo avvolgente, braccioli raccolti e una seduta dalle linee morbide.',
 'Lantana': 'Uno schienale slanciato incontra una struttura dalle linee essenziali.',
 'Lantana Wood Alta': 'Un disegno verticale e leggero, con lo schienale alto a definirne il carattere.',
 'Anemone': 'Una piccola poltrona dalle forme arrotondate e dal carattere deciso.',
 'Genziana': 'Linee pulite e uno schienale compatto per una seduta dal segno misurato.',
 'Genziana Poltrona': 'La famiglia Genziana si apre in una seduta con braccioli e profilo avvolgente.',
 'Calendula': 'Uno schienale sagomato disegna una silhouette riconoscibile.',
 'Calendula Poltrona': 'Un volume accogliente, definito da braccioli e schienale in continuità.',
 'Petunia': 'Il profilo curvo dello schienale accompagna una seduta dalle proporzioni raccolte.',
 'Peonia': 'Forme morbide e braccioli integrati danno vita a una poltrona compatta.',
 'Viola': 'Uno schienale alto e una silhouette sottile interpretano la seduta imbottita.',
 'Magnolia': 'Uno schienale ampio e linee lievemente inclinate compongono una seduta essenziale.',
 'Gerbera': 'Una silhouette leggera, con uno schienale sagomato e una seduta morbida.',
 'Datura': 'Il legno è protagonista: schienale arrotondato e struttura a vista, senza eccessi.',
 'Datura Imbottita': 'Il disegno Datura incontra una seduta imbottita, lasciando in vista la struttura.',
 'Iris': 'Proporzioni equilibrate e uno schienale arrotondato danno forma a un segno familiare.',
 'Camelia': 'Un disegno slanciato, dal profilo continuo e dalle proporzioni eleganti.',
 'Rosa': 'Una struttura a vista e uno schienale raccolto per una seduta dal tratto sobrio.',
 'Pozzetto': 'Una poltrona compatta, con schienale ampio e volumi che invitano alla sosta.',
 'Achillea': 'Una scocca avvolgente e braccioli morbidi definiscono una seduta dal carattere contemporaneo.',
 'Artemisia': 'Un disegno essenziale e impilabile, come mostrano le immagini del modello.',
 'Bambù': 'Uno schienale alto e una struttura in legno a vista disegnano una silhouette leggera.',
 'Camelia Sister': 'Uno schienale slanciato e un profilo continuo per una seduta dal carattere discreto.',
 'Camelia Pouf': 'Volumi geometrici e superfici imbottite per completare lo spazio della seduta.',
 'Dalia Imbottita': 'Una struttura in legno a vista, uno schienale ampio e una seduta imbottita.',
 'Fresia': 'Un segno asciutto, con schienale e struttura in legno lasciati a vista.',
 'Fresia Legno': 'Una versione che mette al centro le superfici e la geometria del legno.',
 'Fresia New': 'La famiglia Fresia in una configurazione con seduta imbottita.',
 'Gerbera P': 'La famiglia Gerbera si esprime in una poltrona dalle linee avvolgenti.',
 'Halesia': 'Uno schienale ampio e una struttura lineare, in un equilibrio di pieni e vuoti.',
 'Margherita': 'Uno schienale curvo e una silhouette affusolata danno carattere alla seduta.',
 'Melissa': 'Un profilo arrotondato e una base a vista per una seduta dall’aspetto leggero.',
 'Pouf': 'Una seduta bassa e compatta, dalle forme morbide e dalla base a vista.',
 'Mimosa': 'Un modello della collezione SETA. Contattaci per ricevere immagini e informazioni sul prodotto.'
}
armchairs = {'Primula','Anemone','Genziana Poltrona','Calendula Poltrona','Peonia','Pozzetto','Achillea','Gerbera P'}
products = []
for name, files in groups.items():
    # Prefer PNG over duplicate TIFF/JPEG exports of the same photograph.
    unique = {}
    for p in sorted(files, key=lambda p: (p.suffix.lower() != '.png',p.name)):
        unique.setdefault(p.stem.lower(), p)
    images = []
    for i, p in enumerate(unique.values(), 1):
        stem = f'{slug(name)}-{i:02}'
        im = ImageOps.exif_transpose(Image.open(p)).convert('RGBA')
        # Trim transparent canvas only; keep every visible pixel, including shadows.
        bbox = im.getbbox()
        if bbox: im = im.crop(bbox)
        for suffix, size, quality in [('large', 1440, 87),('thumb', 600, 82)]:
            target = OUT / f'{stem}-{suffix}.webp'
            if not target.exists():
                cp = im.copy(); cp.thumbnail((size,size), Image.Resampling.LANCZOS)
                cp.save(target,'WEBP',quality=quality,method=5)
        images.append({'large':f'assets/images/{stem}-large.webp','thumb':f'assets/images/{stem}-thumb.webp','source':p.name})
    products.append({'slug':slug(name),'name':name,'category':'Poltrone' if name in armchairs else ('Pouf' if 'Pouf' in name else 'Sedie'),'description':descriptions[name],'images':images})

# The original Mimosa photographs are Affinity documents, not browser images.
products.append({'slug':'mimosa','name':'Mimosa','category':'Sedie','description':descriptions['Mimosa'],'images':[], 'assetNote':'Immagini da esportare dai file 19 Mimosa *.afphoto.'})
products.sort(key=lambda p: p['name'].casefold())
dest=ROOT/'content'/'products.json'
dest.write_text(json.dumps(products,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'{len(products)} models; {sum(len(p["images"]) for p in products)} photographs; {(sum(p.stat().st_size for p in OUT.iterdir())/1024/1024):.1f} MB optimized assets')
