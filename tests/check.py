"""Run against a local server from the repository root with Python Playwright."""
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET
from io import BytesIO

from PIL import Image, ImageChops, ImageColor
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

def download(page, button, name):
    with page.expect_download() as event:
        page.locator(button).click()
    assert event.value.suggested_filename == name
    return event.value.path().read_bytes()


def check_png(data, width, height, transparent=False):
    image = Image.open(BytesIO(data))
    assert image.format == 'PNG' and image.size == (width, height)
    image = image.convert('RGBA')
    assert image.getchannel('A').getextrema() == ((0, 255) if transparent else (255, 255))
    assert any(lo != hi for lo, hi in image.convert('RGB').getextrema())
    return image


def check_sheet(page, offline, url, width, height, percent):
    page.wait_for_selector('#sheet[href]')
    stem = f'{Path(url).stem}-repeat-{width}x{height}-{percent}pct'
    data = download(page, '#sheet', stem + '.svg')
    # Exact SVG used for the displayed image, including the crop and scale.
    assert page.eval_on_selector('#art', 'async img => (await fetch(img.src)).text()') == data.decode()
    root = ET.fromstring(data)
    assert root.get('viewBox') == f'0 0 {width} {height}'
    pattern = root.find('{*}defs/{*}pattern')
    source = ET.parse(url).getroot()
    assert pattern.get('viewBox') == source.get('viewBox')
    tw, th = [int(source.get(dim)) * percent // 100 for dim in ('width', 'height')]
    assert (int(pattern.get('width')), int(pattern.get('height'))) == (tw, th)
    assert pattern.get('patternUnits') == 'userSpaceOnUse'
    assert root[1].get('fill') == source.find('{*}rect').get('fill')
    assert root[2].get('fill') == 'url(#tile)'
    for element in root.iter():
        assert element.tag.split('}')[-1] in {'svg', 'title', 'defs', 'pattern', 'rect', 'circle', 'path', 'g'}
        for attr, value in element.attrib.items():
            assert not attr.startswith('on') and not attr.endswith('href')
            assert 'url' not in value.lower() or value == 'url(#tile)'
    image = check_png(download(page, '#png', stem + '.png'), width, height)
    # A last, partially visible tile must match the same pixels at the origin.
    for dx, dy in [(tw, 0), (0, th)]:
        a = image.crop((0, 0, width-dx, height-dy))
        b = image.crop((dx, dy, width, height))
        assert not ImageChops.difference(a, b).convert("RGB").getbbox(), stem
    # Reopen the downloaded SVG as its own document with the network disabled.
    offline.set_viewport_size({'width': width, 'height': height})
    offline.route(URL + stem + ".svg", lambda route: route.fulfill(content_type="image/svg+xml", body=data), times=1)
    offline.goto(URL + stem + ".svg")
    rendered = Image.open(BytesIO(offline.screenshot())).convert('RGB')
    assert not ImageChops.difference(rendered, image.convert('RGB')).getbbox(), stem


def check_limits(page):
    page.select_option('#preset', 'custom')
    for w, h, message in [('', '640', '整数'), ('0', '640', '整数'), ('1.5', '640', '整数'),
                          ('4097', '100', '整数'), ('4000', '4000', '万画素')]:
        page.fill('#width', w)
        page.fill('#height', h)
        assert message in page.inner_text('#error')
        assert page.is_disabled('#png') and not page.get_attribute('#sheet', 'href')
    page.fill('#width', '3200')
    page.fill('#height', '3200')
    page.fill('#scale', '50')
    assert '反復' in page.inner_text('#error')
    page.fill('#scale', '200')
    page.wait_for_selector('#sheet[href]')
    assert not page.inner_text('#error')


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    offline = browser.new_page()
    offline.context.set_offline(True)
    page = browser.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('response', lambda r: errors.append(r.url) if not r.ok else None)
    page.on('request', lambda r: errors.append(r.url) if not r.url.startswith((URL, 'blob:' + URL)) else None)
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
            if width == 1360:
                # All single images are exported while the dark preview is active.
                if url in ('assets/reef.svg', 'assets/roof.svg', 'assets/breeze.svg'):
                    page.select_option('#size', index=1 if not tile else 2)
                w, h = map(int, page.input_value('#size').split('x'))
                assert w * int(svg.get('height')) == h * int(svg.get('width'))
                name = f'{Path(url).stem}-single-{w}x{h}.png'
                image = check_png(download(page, '#png', name), w, h, h * 10 == w)
                # All solid paints in the original survive the conversion unchanged.
                colors = {ImageColor.getrgb(v) for node in svg.iter()
                          for v in node.attrib.values() if v.startswith('#')}
                rendered = {rgb for count, rgb in image.convert('RGB').getcolors(65536) if count > 10}
                assert colors <= rendered, (url, colors - rendered)
            if tile:
                page.check('#repeat')
                page.wait_for_selector('#sheet[href]')
                assert page.locator('#viewer').evaluate('d => d.scrollWidth === d.clientWidth')
                if width == 1360:
                    check_sheet(page, offline, url, 1920, 1080, 200)
                    if url == urls[0]:
                        for preset in ['2480x3508', '3508x2480']:
                            page.select_option('#preset', preset)
                            check_sheet(page, offline, url, *map(int, preset.split('x')), 200)
                        check_limits(page)
                    page.select_option('#preset', 'custom')
                    page.fill('#width', '631')
                    page.fill('#height', '397')
                    page.fill('#scale', '125')
                    check_sheet(page, offline, url, 631, 397, 125)
            with page.expect_download() as original:
                page.locator('#save').click()
            assert original.value.path().read_bytes() == Path(url).read_bytes()
            page.keyboard.press('Escape')
            assert not page.locator('#viewer').is_visible()
    # A failed encoder must report the failure and leave the original available.
    cards.first.locator('button').click()
    page.evaluate('() => { HTMLCanvasElement.prototype.toBlob = callback => callback(null) }')
    page.click('#png')
    assert '生成できません' in page.inner_text('#error')
    assert page.get_attribute('#save', 'href') == urls[0]
    assert not errors, errors
    browser.close()
    print('PASS: 12 assets, 6 viewport widths, 24 originals, 12 single PNGs, 14 SVG/PNG pairs')
