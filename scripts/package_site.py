"""Copy only deployable website files to dist, excluding originals and working files."""
from pathlib import Path
import shutil

ROOT=Path(__file__).resolve().parents[1]
dest=ROOT/'dist'
dest.mkdir(exist_ok=True)
for p in ROOT.glob('*.html'):
    shutil.copy2(p,dest/p.name)
for folder in ('prodotti','assets'):
    shutil.copytree(ROOT/folder,dest/folder,dirs_exist_ok=True)
print(f'Ready: {len(list(dest.rglob("*.html")))} HTML pages in dist')
