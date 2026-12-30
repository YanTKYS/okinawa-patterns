"""Run against a local server from the repository root with Python Playwright."""
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET
from io import BytesIO

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

URL = 'http://127.0.0.1:3000/'
assets = set(Path('assets').glob('*.svg'))
for file in assets:
    data = file.read_text()
    assert '<!' not in data and '<?' not in data
    root = ET.fromstring(data)
    assert root.tag == '{http://www.w3.org/2000/svg}svg'
    assert root.get('viewBox') == f"0 0 {root.get('width')} {root.get('height')}"
    for element in root.iter():
        assert element.tag.split('}')[-1] in {'svg', 'title', 'g', 'circle', 'rect', 'path'}
        assert set(element.attrib) <= {
            'width', 'height', 'viewBox', 'x', 'y', 'cx', 'cy', 'r', 'd', 'fill',
            'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin', 'transform'
        }
        assert all('url' not in v.lower() for v in element.attrib.values())

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    page = browser.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('response', lambda r: errors.append(r.url) if not r.ok else None)
    page.on('request', lambda r: errors.append(r.url) if not r.url.startswith(URL) else None)
    assert page.goto(URL).ok
    cards = page.locator('article')
    urls = page.locator('article a').evaluate_all("links => links.map(a => a.getAttribute('href'))")
    assert len(urls) == len(set(urls)) == 12
    assert {Path(u) for u in urls} == assets - {Path('assets/mark.svg')}
    for width in [320, 360, 720, 768, 1024, 1360]:
        page.set_viewport_size({'width': width, 'height': 800})
        assert page.evaluate('document.documentElement.scrollWidth') == width
        for btn, count in zip(page.locator('#filters button').all(), [12, 6, 3, 3], strict=True):
            btn.click()
            assert page.locator('article:visible').count() == count
        page.locator('#filters button').first.click()
    for width in [360, 1360]:
        page.set_viewport_size({'width': width, 'height': 860})
        for card, url in zip(cards.all(), urls, strict=True):
            svg = ET.parse(url).getroot()
            card.locator('button').click()
            assert page.locator('#name').inner_text() == svg[0].text
            assert page.locator('#viewer').evaluate('d => d.scrollWidth === d.clientWidth')
            assert page.locator('#save').get_attribute('href') == url
            page.check('#dark')
            assert page.locator('#preview.dark').is_visible()
            tile = card.get_attribute('data-type') == '文様'
            assert page.locator('#repeat').is_visible() == tile
            if tile:
                page.check('#repeat')
                assert page.locator('#preview.tile').is_visible()
                if width == 1360:
                    # Compare adjacent repetitions across both axes including their joins.
                    image = Image.open(BytesIO(page.locator('#preview').screenshot()))
                    for axis, size in enumerate(['width', 'height']):
                        dx, dy = (int(svg.get(size)), 0) if axis == 0 else (0, int(svg.get(size)))
                        a = image.crop((20, 20, image.width-20-dx, image.height-20-dy))
                        b = image.crop((20+dx, 20+dy, image.width-20, image.height-20))
                        assert not ImageChops.difference(a, b).getbbox(), url
            with page.expect_download() as download:
                page.locator('#save').click()
            assert download.value.path().read_bytes() == Path(url).read_bytes()
            page.keyboard.press('Escape')
            assert not page.locator('#viewer').is_visible()
    assert not errors, errors
    browser.close()
    print('PASS: 12 assets, 6 viewport widths, 24 downloads, 6 repeat previews')
