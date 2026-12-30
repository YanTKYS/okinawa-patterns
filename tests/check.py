"""Run against a local server from the repository root with Python Playwright.

With no arguments every part runs. Name parts to run them in separate processes:
base, export:1/2, export:2/2, variants:1/2, variants:2/2, ...
"""
from pathlib import Path
from urllib.parse import urljoin
import os
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from io import BytesIO

from PIL import Image, ImageChops, ImageColor, ImageFilter
from playwright.sync_api import sync_playwright

URL = os.environ.get('GALLERY_URL', 'http://127.0.0.1:3000/').rstrip('/') + '/'
assets = set(Path('assets').glob('*.svg'))
a4_files = set(Path('assets/a4').glob('*.svg'))
# Derive expected membership independently of the JS catalog and rendered cards.
scope = Path('LICENSE.md').read_text(encoding='utf-8-sig')
groups = {'文様': set(), '罫線・帯': set(), '背景': set()}
for row in scope.splitlines():
    if row.startswith('| `'):
        _, slug, _, category, *_ = row.split('|')
        groups[category.strip()].add(Path('assets', slug.strip().strip('`') + '.svg'))
originals = assets - {Path('assets/mark.svg')}
# Backgrounds whose original palette needs light text, listed independently of gallery.js.
dark_covers = {'assets/reef.svg', 'assets/moonhill.svg'}
assert all(groups.values()) and set.union(*groups.values()) == originals
assert sum(map(len, groups.values())) == len(originals)
assert a4_files == {Path('assets/a4', f'{path.stem}-{paper}.svg')
                    for path in groups['背景'] for paper in ('portrait', 'landscape')}

for file in assets | a4_files:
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


def check_sheet(page, offline, url, width, height, percent, tone='', drawing=None):
    page.wait_for_selector('#sheet[href]')
    name = Path(url).stem + (f'-{tone}' if tone else '')
    stem = f'{name}-repeat-{width}x{height}-{percent}pct'
    data = download(page, '#sheet', stem + '.svg')
    # Exact SVG used for the displayed image, including the crop and scale.
    assert page.eval_on_selector('#art', 'async img => (await fetch(img.src)).text()') == data.decode()
    root = ET.fromstring(data)
    assert root.get('viewBox') == f'0 0 {width} {height}'
    pattern = root.find('{*}defs/{*}pattern')
    source = ET.parse(url).getroot() if drawing is None else drawing
    assert paints(pattern) == paints(source)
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


def paints(root):
    return {ImageColor.getrgb(value) for node in root.iter()
            for value in node.attrib.values() if value.startswith('#')}


def check_palettes(page, urls):
    # Every paint in the originals, wide and A4, has exactly one row, and no row is unused.
    tables = page.evaluate('palettes')
    assert list(tables) == [Path(url).stem for url in urls]
    for url in urls:
        slug = Path(url).stem
        files = [Path(url), *Path('assets/a4').glob(f'{slug}-*.svg')]
        rows = [row[0] for row in tables[slug]]
        assert len(rows) == len(set(rows)), slug
        for file in files:
            used = set(re.findall('#[0-9a-f]{6}', file.read_text()))
            assert used <= set(rows), file
        assert set(rows) == set(re.findall('#[0-9a-f]{6}', ''.join(f.read_text() for f in files))), slug


def check_seams(page, url):
    # Shapes cut at an edge must continue on the opposite one: drawing the eight
    # neighbouring tiles without clipping may not add anything but antialiasing.
    text = Path(url).read_text()
    root = ET.fromstring(text)
    w, h = int(root.get('width')), int(root.get('height'))
    ground, body = re.search(r'</title>\s*(<rect[^>]*>)(.*)</svg>', text, re.S).groups()
    around = ''.join(f'<g transform="translate({x*w} {y*h})">{body}</g>'
                     for x in (-1, 0, 1) for y in (-1, 0, 1) if x or y)
    page.set_viewport_size({'width': w*3, 'height': h*3})
    images = []
    for shapes in (body, around + body):
        page.set_content(f'<style>*{{margin:0}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" '
                         f'width="{w*3}" height="{h*3}" viewBox="0 0 {w} {h}">{ground}{shapes}</svg>')
        images.append(Image.open(BytesIO(page.screenshot())).convert('RGB'))
    diff = ImageChops.difference(*images).convert('L').point(lambda v: 255 if v > 40 else 0)
    assert not diff.filter(ImageFilter.MinFilter(3)).getbbox(), url


def check_variant(page, url, tone, paper):
    slug = Path(url).stem
    is_a4 = paper != 'wide'
    base = f'{slug}-a4-{paper}' if is_a4 else slug
    stem = base if tone == 'original' else f'{base}-{tone}'
    page.check(f'[name=tone][value={tone}]')
    page.wait_for_selector('#png:enabled')
    svg = download(page, '#save', stem + '.svg')
    assert page.eval_on_selector('#art', 'async img => (await fetch(img.src)).text()') == svg.decode()
    drawing = ET.fromstring(svg)
    source = Path('assets/a4', f'{slug}-{paper}.svg') if is_a4 else Path(url)
    original = ET.parse(source).getroot()
    # The geometry and the set of allowed attributes cannot change with the palette.
    for new, old in zip(drawing.iter(), original.iter(), strict=True):
        assert new.tag == old.tag and new.attrib.keys() == old.attrib.keys()
        for attr, value in old.attrib.items():
            if attr in ('fill', 'stroke') and value.startswith('#'):
                assert new.get(attr).startswith('#') and len(new.get(attr)) == 7
            else:
                assert new.get(attr) == value
    colors = paints(drawing)
    if tone == 'original':
        assert svg == source.read_bytes()
    else:
        assert colors != paints(original)
        if tone == 'mono':
            assert all(r == g == b for r, g, b in colors)
            assert min(r for r, _, _ in colors) < 100
        else:
            assert min(min(rgb) for rgb in colors) >= 155
    if is_a4:
        portrait = paper == 'portrait'
        w, h = (2480, 3508) if portrait else (3508, 2480)
        sw, sh = map(int, (drawing.get('width'), drawing.get('height')))
        assert sw * (297 if portrait else 210) == sh * (210 if portrait else 297)
        assert not page.is_visible('#size') and page.is_visible('#a4')
    else:
        w, h = map(int, page.input_value('#size').split('x'))
    data = download(page, '#png', f'{stem}-single-{w}x{h}.png')
    image = check_png(data, w, h, h * 10 == w)
    rgb = image.convert('RGB')
    assert colors <= {v for _, v in rgb.getcolors(65536)}, stem
    if is_a4:
        # Keep the common central text and chart area entirely clear.
        body = rgb.crop((int(.14*w), int(.17*h), int(.86*w), int(.76*h)))
        assert len(body.getcolors(2) or []) == 1, stem
    return drawing


def check_variants(page, offline, pairs):
    for card, url in pairs:
        card.locator('button').click()
        page.wait_for_selector('#png:enabled')
        assert page.is_checked('[value=original]') and not page.is_checked('#repeat')
        assert page.input_value('#paper') == 'wide' and not page.is_checked('#dark')
        cover = card.get_attribute('data-type') == '背景'
        assert page.is_visible('#paper') == cover
        for paper in (['wide', 'portrait', 'landscape'] if cover else ['wide']):
            if cover:
                page.select_option('#paper', paper)
                note = page.inner_text('#description')
                assert note and 'undefined' not in note, url
                if paper == 'wide':
                    assert ('白い文字' in note) == (url in dark_covers), url
            for tone in (['light', 'mono', 'original'] if paper != 'wide' else ['light', 'mono']):
                drawing = check_variant(page, url, tone, paper)
                if cover:
                    description = page.inner_text('#description')
                    assert description and 'undefined' not in description
                    if url in dark_covers:
                        assert ('白い文字' if tone == 'original' else '濃い文字') in description
                if page.is_visible('#repeat'):
                    page.check('#repeat')
                    page.select_option('#preset', 'custom')
                    page.fill('#width', '631')
                    page.fill('#height', '397')
                    page.fill('#scale', '125')
                    if tone == 'mono':
                        page.check('[value=light]')
                        page.check('[value=mono]')
                    check_sheet(page, offline, url, 631, 397, 125, tone, drawing)
                    page.uncheck('#repeat')
        page.check('[value=original]')
        if cover:
            page.select_option('#paper', 'wide')
        page.wait_for_selector('#png:enabled')
        assert page.get_attribute('#save', 'href') == url
        assert card.locator('a').get_attribute('href') == url
        page.keyboard.press('Escape')


def check_license(page, urls):
    for location in ('footer', '#info', '#viewer'):
        assert page.locator(f'{location} a[href="license.html"]').count() == 1
        notice = page.locator(location).text_content()
        assert 'CC0 1.0' in notice and 'マージ' not in notice
    with page.expect_popup() as popup:
        page.locator('footer a[href="license.html"]').click()
    terms = popup.value
    for width in [320, 1360]:
        terms.set_viewport_size({'width': width, 'height': 800})
        assert terms.evaluate('document.documentElement.scrollWidth') == width
    assert all(word in terms.inner_text('main') for word in ('CC0 1.0', 'MIT', 'サイト印', '非公式'))
    links = terms.locator('a').evaluate_all("links => links.map(a => a.getAttribute('href'))")
    assert {'https://github.com/YanTKYS/okinawa-patterns/blob/main/LICENSE.md', 'LICENSES/CC0-1.0.txt', 'LICENSES/MIT.txt'} <= set(links)
    for link in links:
        if not link.startswith('https://'):
            assert page.request.get(urljoin(terms.url, link)).ok
    terms.close()
    # The public link opens GitHub. Verify scope from the local copy offline.
    assert page.request.get(URL + 'LICENSE.md').ok
    text = scope
    assert '沖縄文様集' in text and 'マージ前' not in text
    copyright_line = 'Copyright (c) 2026 YanTKYS'
    assert copyright_line in text and copyright_line in Path('LICENSES/MIT.txt').read_text()
    rows = [line for line in text.splitlines() if line.startswith('| ')]
    listed = re.findall(r'\]\((assets/[^)]+\.svg)\)', '\n'.join(rows))
    assert sorted(listed) == sorted(urls + [str(path) for path in a4_files])
    samples = list(Path('docs/samples').glob('*'))
    assert {path.suffix for path in samples} == {'.svg', '.png'}
    for path in [*samples, Path('LICENSES/CC0-1.0.txt'), Path('LICENSES/MIT.txt')]:
        assert path.is_file() and f']({path})' in text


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


def check_columns(page, width):
    """Tiles pair up on narrow screens; bands and backgrounds keep the full width there."""
    cards = page.evaluate("""() => [...document.querySelectorAll('article:not([hidden])')].map(card => {
        const box = element => { const r = element.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom] };
        const range = document.createRange();
        range.selectNodeContents(card.querySelector('.caption').firstChild);
        return { type: card.dataset.type, card: box(card), title: box(range),
                 caption: box(card.querySelector('.caption')), save: box(card.querySelector('a')) };
    })""")
    gallery = page.locator('#gallery').bounding_box()
    for card in cards:
        left, top, right, bottom = card['card']
        share = (right - left) / gallery['width']
        if width <= 720:
            low, high = (.4, .5) if card['type'] == '文様' else (.99, 1.01)
        else:
            low, high = (.4, .5) if width <= 950 else (.28, .34)
        assert low <= share <= high, (width, card)
        title, save = card['title'], card['save']
        # The whole name stays inside its caption and never runs under the save button.
        assert title[1] >= card['caption'][1] - 1 and title[3] <= card['caption'][3] + 1, (width, card)
        assert title[2] <= save[0] and save[2] <= right + 1, (width, card)
        assert min(save[2] - save[0], save[3] - save[1]) >= 40, (width, card)
    # A complete row has no holes: neighbouring tiles share the same top edge.
    tiles = [card for card in cards if card['type'] == '文様']
    if width <= 720:
        assert all(abs(a['card'][1] - b['card'][1]) < 1 for a, b in zip(tiles[::2], tiles[1::2]))


def share(part, pairs):
    """'name:2/3' takes every third card, starting from the second."""
    index, count = map(int, (part.partition(':')[2] or '1/1').split('/'))
    assert 1 <= index <= count
    return pairs[index-1::count]


def check_base(page, offline, pairs, urls):
    repo = 'https://github.com/YanTKYS/okinawa-patterns'
    assert page.locator('header .bundle').get_attribute('href') == repo + '/releases/latest'
    assert page.locator(f'footer a[href="{repo}/blob/main/docs/guide.md"]').is_visible()
    public = 'https://yantkys.github.io/okinawa-patterns/'
    assert page.get_attribute('meta[property="og:url"]', 'content') == public
    assert page.get_attribute('meta[property="og:image"]', 'content') == public + 'docs/social-preview.png'
    assert page.request.get(URL + 'docs/social-preview.png').ok
    check_license(page, urls)
    check_palettes(page, urls)
    for width in [320, 360, 375, 720, 768, 1024, 1360]:
        page.set_viewport_size({'width': width, 'height': 800})
        assert page.evaluate('document.documentElement.scrollWidth') == width
        assert page.locator('header .bundle').is_visible()
        assert page.locator('.hero p').evaluate('p => p.offsetHeight <= 2 * parseFloat(getComputedStyle(p).lineHeight) + 1')
        expected = {'すべて': originals, **groups}
        for btn, (label, paths) in zip(page.locator('#filters button').all(), expected.items(), strict=True):
            assert btn.inner_text() == label
            btn.click()
            visible = page.locator('article:visible a').evaluate_all("links => links.map(a => a.getAttribute('href'))")
            assert len(visible) == len(paths) and {Path(url) for url in visible} == paths
            assert page.inner_text('.toolbar output') == f'{len(paths)} 点'
            check_columns(page, width)
        page.locator('#filters button').first.click()
    for card, url in pairs:
        if card.get_attribute('data-type') == '文様':
            check_seams(offline, url)


def check_exports(page, offline, pairs, urls):
    for width in [360, 1360]:
        page.set_viewport_size({'width': width, 'height': 860})
        for card, url in pairs:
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
                colors = paints(svg)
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


def check_failures(page, cards, urls):
    # A late response from a previous palette must not replace the final preview.
    page.set_viewport_size({'width': 320, 'height': 780})
    page.locator('article[data-type="背景"] button').first.click()
    page.wait_for_selector('#png:enabled')
    page.select_option('#paper', 'portrait')
    page.evaluate("""() => {
        for (const tone of ['light', 'original', 'mono']) {
            document.querySelector('[name=tone][value=' + tone + ']').click()
        }
    }""")
    page.wait_for_selector('#png:enabled')
    assert page.get_attribute('#save', 'download') == 'lagoon-a4-portrait-mono.svg'
    assert page.locator('#viewer').evaluate('d => d.scrollWidth === d.clientWidth')
    page.keyboard.press('Escape')
    # A failed encoder must report the failure and leave the original available.
    cards.first.locator('button').click()
    page.evaluate('() => { HTMLCanvasElement.prototype.toBlob = callback => callback(null) }')
    page.click('#png')
    assert '生成できません' in page.inner_text('#error')
    assert page.get_attribute('#save', 'href') == urls[0]


PARTS = sys.argv[1:] or ['base', 'export', 'variants']
assert all(re.fullmatch(r'base|(export|variants)(:\d+/\d+)?', part) for part in PARTS), PARTS
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    offline = browser.new_page()
    offline.context.set_offline(True)
    def open_gallery():
        page = browser.new_page()
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('response', lambda r: errors.append(r.url) if not r.ok else None)
        allowed = (URL, 'blob:' + urljoin(URL, '/'))
        page.on('request', lambda r: errors.append(r.url) if not r.url.startswith(allowed) else None)
        assert page.goto(URL).ok
        return page

    errors = []
    page = open_gallery()
    cards = page.locator('article')
    urls = page.locator('article a').evaluate_all("links => links.map(a => a.getAttribute('href'))")
    assert len(urls) == len(set(urls)) == len(originals)
    assert {Path(u) for u in urls} == originals
    for part in PARTS:
        if part == 'base':
            check_base(page, offline, list(zip(cards.all(), urls, strict=True)), urls)
            check_failures(page, cards, urls)
            continue
        # Bound the number of downloads per browser context. Each background
        # exercises eight variants in both formats.
        indices = share(part, list(range(len(urls))))
        for start in range(0, len(indices), 5):
            batch = open_gallery()
            pairs = [(batch.locator('article').nth(i), urls[i]) for i in indices[start:start+5]]
            if part.startswith('export'):
                check_exports(batch, offline, pairs, urls)
            else:
                check_variants(batch, offline, pairs)
            batch.context.close()
    assert not errors, errors
    browser.close()
    if sys.argv[1:]:
        print('PASS:', *PARTS)
    else:
        print(f'PASS: {len(originals)} assets, {len(a4_files)} A4 layouts, '
              f'{3 * (len(originals) + len(a4_files))} single combinations, '
              f'{len(groups["文様"])} seamless tiles')
