"""Export the homepage as a single offline HTML file (fonts, images, CSS, JS included)."""
import base64
import mimetypes
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path.home() / 'Downloads' / 'Yuming_Du_Homepage_Preview.html'

def data_uri(path: Path) -> str:
    media_type = mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
    encoded = base64.b64encode(path.read_bytes()).decode('ascii')
    return f'data:{media_type};base64,{encoded}'

page = (ROOT / 'index.html').read_text()
css = (ROOT / 'assets/site.css').read_text()
css = re.sub(r"url\(['\"]?([^)'\"]+)['\"]?\)", lambda m: f"url('{data_uri(ROOT / 'assets' / m[1])}')", css)
page = page.replace('<link rel="stylesheet" href="assets/site.css">', f'<style>{css}</style>')
page = re.sub(r'<link rel="preload"[^>]+>', '', page)
page = page.replace('href="assets/favicon.svg"', f'href="{data_uri(ROOT / "assets/favicon.svg")}"')
page = re.sub(r'src="(assets/(?:images|videos)/[^\"]+)"', lambda m: f'src="{data_uri(ROOT / m[1])}"', page)
page = re.sub(r'poster="(assets/images/[^\"]+)"', lambda m: f'poster="{data_uri(ROOT / m[1])}"', page)
js = (ROOT / 'assets/site.js').read_text()
page = page.replace('<script src="assets/site.js" defer></script>', f'<script>{js}</script>')
OUTPUT.write_text(page)
print(f'Offline preview: {OUTPUT} ({OUTPUT.stat().st_size:,} bytes)')
