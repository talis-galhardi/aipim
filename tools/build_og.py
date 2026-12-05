#!/usr/bin/env python3
"""Builds the Open Graph card: the 1200x630 image a link preview (LinkedIn, Slack, WhatsApp) shows for the
Storybook, referenced by `.storybook/main.js` as `og-image.png`.

The source is never typed by hand: `brand/symbol.svg` (the Symbol drawing, exported from the Masters da marca
page in Figma) and the semantic colors and heading type of `tokens/tokens.json`. Change the tokens or the brand
file and this follows. The page is rendered in a headless browser so the real web fonts (Antonio, Karla,
`node_modules/@fontsource/*`) measure and hint the way they do on the site, not the way a raster library guesses.

    python3 tools/build_og.py          # writes .storybook/public/og-image.png and its stamp
    python3 tools/build_og.py --check  # exits 1 if the committed PNG is out of date, same as the other build_*.py scripts

Writing needs Playwright for Python with Chromium (pip install playwright; playwright install chromium), already
used by tools/verify_web.py and tools/verify_storybook.py, and the fonts of `npm ci`.

`--check` needs neither. A screenshot is not the same byte for byte on two machines (Linux and macOS hint fonts
differently), so the check does not render: it compares a hash of the page's inputs (the HTML with the symbol and
the tokens, and the version of each font package in package-lock.json) with the one written next to the PNG.
"""
import base64
import hashlib
import json
import sys

from aipim_tools import ROOT, path, read

OUTPUT = '.storybook/public/og-image.png'
STAMP = '.storybook/og-image.sha256'
WIDTH, HEIGHT = 1200, 630
FONT_FILES = {
    'Antonio': ('node_modules/@fontsource/antonio/files/antonio-latin-700-normal.woff2', 700),
    'Karla': ('node_modules/@fontsource/karla/files/karla-latin-400-normal.woff2', 400),
}


def semantic(tokens, role):
    return tokens['semantic']['light'][role]['$extensions']['hex']


def font_face(family, rel, weight):
    with open(path(rel), 'rb') as f:
        data = base64.b64encode(f.read()).decode('ascii')
    return (
        f"@font-face {{ font-family: '{family}'; src: url(data:font/woff2;base64,{data}) format('woff2'); "
        f'font-weight: {weight}; }}'
    )


def font_versions():
    """Stands in for the embedded fonts in the stamp: the font files are only there after `npm ci`."""
    packages = json.loads(read('package-lock.json'))['packages']
    lines = []
    for family, (rel, weight) in FONT_FILES.items():
        package = '/'.join(rel.split('/')[:3])
        lines.append(f'/* {family} {weight}: {rel} from {package} {packages[package]["version"]} */')
    return '\n'.join(lines)


def build_html(fonts=None):
    tokens = json.loads(read('tokens/tokens.json'))
    canvas = semantic(tokens, 'bg.canvas')
    ink = semantic(tokens, 'text.primary')
    heading = tokens['font']['heading']['$value'][0]
    display = tokens['text']['display']
    symbol = read('brand/symbol.svg')
    if fonts is None:
        fonts = '\n'.join(font_face(family, rel, weight) for family, (rel, weight) in FONT_FILES.items())
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
{fonts}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{
  width: {WIDTH}px; height: {HEIGHT}px; background: {canvas};
  display: flex; align-items: center; justify-content: center; gap: 48px;
}}
.symbol {{ width: 220px; height: 220px; flex-shrink: 0; }}
.wordmark {{
  font-family: '{heading}', sans-serif; font-weight: {display['weight']}; color: {ink};
  font-size: 200px; line-height: 1; letter-spacing: {display['letter-spacing']['value']}em;
  text-transform: {'uppercase' if display['uppercase'] else 'none'};
}}
</style></head>
<body>
<div class="symbol">{symbol}</div>
<div class="wordmark">aipim</div>
</body></html>"""


def stamp():
    return hashlib.sha256(build_html(font_versions()).encode('utf-8')).hexdigest() + '\n'


def render(html):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width': WIDTH, 'height': HEIGHT})
        page.set_content(html)
        page.wait_for_timeout(50)
        png = page.screenshot()
        browser.close()
        return png


def main():
    out = path(OUTPUT)
    if '--check' in sys.argv:
        try:
            current = read(STAMP)
        except FileNotFoundError:
            current = None
        try:
            open(out, 'rb').close()
        except FileNotFoundError:
            current = None
        if current != stamp():
            print(f'Out of date: {OUTPUT}. Run: python3 tools/build_og.py')
            return 1
        print('OK: og-image.png up to date')
        return 0
    png = render(build_html())
    with open(out, 'wb') as f:
        f.write(png)
    with open(path(STAMP), 'w', encoding='utf-8') as f:
        f.write(stamp())
    print(f'Written: {OUTPUT} and {STAMP}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
