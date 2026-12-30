"""Build a Pages directory or an offline SVG archive. Run from the repo root."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

LICENSES = ('LICENSES/CC0-1.0.txt', 'LICENSES/MIT.txt')
SITE = ('index.html', 'license.html', 'gallery.css', 'gallery.js', 'palettes.js', 'assets/mark.svg',
        'docs/social-preview.png',
        'docs/samples/current-repeat-1920x1080-200pct.svg', 'docs/samples/current-repeat-1920x1080-200pct.png')
REPO = 'https://github.com/YanTKYS/okinawa-patterns'
ET.register_namespace('', 'http://www.w3.org/2000/svg')


def read(name):
    path = Path(name)
    if path.resolve() != Path.cwd() / path:
        raise ValueError(f'Unexpected file path: {name}')
    return path.read_bytes()


def catalog(terms):
    # Load the same data as the browser, without executing DOM code.
    definitions, boundary, _ = read('gallery.js').partition('// ここから画面処理'.encode())
    if not boundary:
        raise ValueError('Missing gallery.js catalog boundary')
    script = definitions + read('palettes.js') + b'\nconsole.log(JSON.stringify([items, palettes]));'
    items, palettes = json.loads(subprocess.check_output(['node', '-'], input=script))
    if not items or [item['id'] for item in items] != list(palettes) or 'mark' in palettes:
        raise ValueError('gallery.js and palettes.js disagree')
    scope = re.findall(r'^\| `([a-z0-9-]+)` \| (.+)$', terms, re.M)
    if sorted(slug for slug, _ in scope) != sorted(palettes):
        raise ValueError('Check the material IDs in LICENSE.md')
    table = dict(scope)
    originals = {}
    for item in items:
        slug, title, group = item['id'], item['title'], item['type']
        if not all(isinstance(item.get(k), str) and item[k].strip() for k in ('title', 'area', 'note')):
            raise ValueError(f'Missing gallery metadata: {slug}')
        if group not in ('文様', '罫線・帯', '背景') or table[slug].split('|')[1].strip() != group:
            raise ValueError(f'Check the category in LICENSE.md: {slug}')
        paths = [f'assets/{slug}.svg']
        if group == '背景':
            info = item.get('background')
            if not isinstance(info, dict) or not isinstance(info.get('dark'), bool):
                raise ValueError(f'Missing background dark flag: {slug}')
            required = ('a4', 'variantNote') if info['dark'] else ('a4',)
            for key in required:
                if not isinstance(info.get(key), str) or not info[key].strip():
                    raise ValueError(f'Missing {key}: {slug}')
            paths += [f'assets/a4/{slug}-{paper}.svg' for paper in ('portrait', 'landscape')]
        links = re.findall(r'\]\(([^)]+)\)', table[slug])
        if sorted(links) != sorted(paths) or f'[{title}]({paths[0]})' not in table[slug]:
            raise ValueError(f'Check the drawings for {slug} in LICENSE.md')
        rows = palettes[slug]
        colors = [row[0] for row in rows]
        if any(len(row) != 3 or not all(re.fullmatch(r'#[0-9a-f]{6}', c) for c in row) for row in rows):
            raise ValueError(f'Invalid palette: {slug}')
        used = set()
        for path in paths:
            data = read(path)
            if group == '文様':
                root = ET.fromstring(data)
                dimensions = [int(root.attrib[axis]) for axis in ('width', 'height')]
                if any(n <= 0 or n % 4 for n in dimensions):
                    raise ValueError(f'Tile dimensions must be multiples of 4: {path}')
            used.update(re.findall(r'#[0-9a-f]{6}', data.decode()))
            originals[path] = slug
        if sorted(used) != sorted(colors):
            raise ValueError(f'Palette does not match originals: {slug}')
    return originals, palettes


def drawings(originals, palettes):
    files = {}
    for path, slug in originals.items():
        data = read(path)
        files[path] = data
        for column, tone in enumerate(('light', 'mono'), 1):
            colors = {row[0]: row[column] for row in palettes[slug]}
            svg = ET.fromstring(data)
            for element in svg.iter():
                for attr in ('fill', 'stroke'):
                    color = element.get(attr)
                    if color and color != 'none':
                        element.set(attr, colors[color])
            files[path.removesuffix('.svg') + f'-{tone}.svg'] = ET.tostring(svg, encoding='utf-8')
    if len(files) != len(originals) * 3:
        raise ValueError('Duplicate SVG name')
    return files


def check_links(files):
    for name, data in files.items():
        if name.endswith('.md'):
            links = re.findall(r'\]\(([^)]+)\)', data.decode())
        elif name.endswith('.html'):
            links = re.findall(r'(?:href|src)="([^"]+)"', data.decode())
        elif name.endswith('.css'):
            links = re.findall(r'url\(([^)]+)\)', data.decode())
        else:
            continue
        for link in links:
            if link.startswith('https://') and 'index.html' in files:
                continue
            target = link.split('#')[0]
            if target not in ('', './') and target not in files:
                raise ValueError(f'{name}: missing {link}')


def stage(output, terms, originals):
    files = {name: read(name) for name in (*SITE, *LICENSES, *originals)}
    # The investigation lives on GitHub, not in the public site.
    files['LICENSE.md'] = terms.replace('(docs/rights.md#', f'({REPO}/blob/main/docs/rights.md#').encode('utf-8-sig')
    check_links(files)
    output.mkdir(parents=True)
    for name, data in files.items():
        dest = output / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    print(f'{output}: {len(files)} files')


def package(output, version, terms, originals, palettes):
    if not re.fullmatch(r'v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}', version):
        raise ValueError('Use a version such as v0.1.0')
    files = drawings(originals, palettes)
    count = len(files)
    name = f'okinawa-patterns-{version}-svg.zip'
    summary = f'沖縄文様集 {version} ・ {len(palettes)}題材、{count}通りのSVG'
    notes = f'''{summary}

`{name}` に原色・淡色・単色と背景のA4縦横を収録しています。
素材はCC0 1.0、付属の自作文書はMITです。対象と除外事項は同梱のLICENSE.mdをご覧ください。
'''
    guide = f'''# {summary}

[題材と原本の一覧・利用条件](LICENSE.md) から図案を選び、SVGを文書やスライドに画像として挿入します。
縦横比を保って拡縮してください。帯の背景は透明です。

- `assets/` に文様・罫線と帯・16:9背景、`assets/a4/` に縦（portrait）と横（landscape）の背景があります。
- 各構図の原色と同じ場所に、末尾が `-light.svg` の淡色と `-mono.svg` の単色があります。
- PNGと寸法を指定した敷き詰め画像はギャラリーで生成できます。このZIPには含みません。

素材は[CC0 1.0](LICENSES/CC0-1.0.txt)、付属の自作文書は[MIT](LICENSES/MIT.txt)です。
サイト印・合成見本・コードは同梱していません。
'''
    # Keep the scope and exclusions. Unlink references to files absent from the archive.
    terms = re.sub(r'\n\n\[[^]]+\]\(docs/rights\.md#approval\)', '', terms)
    terms = re.sub(r'\[([^]]+)\]\((?:docs/samples/[^)]+|assets/mark\.svg)\)', r'\1', terms)
    # Omit the preview HTML source from the offline scope notes.
    terms = terms.replace("- 紹介画像の編集用原稿（`docs/social-preview.html`）\n", "")
    files.update({path: read(path) for path in LICENSES})
    files.update({'LICENSE.md': terms.encode(), 'README.md': guide.encode()})
    check_links(files)
    output.mkdir(parents=True)
    path = output / name
    with ZipFile(path, 'x') as archive:
        for member, data in sorted(files.items()):
            # Fixed timestamp and permissions, independent of checkout time.
            archive.writestr(ZipInfo(member), data, compress_type=ZIP_DEFLATED)
    with ZipFile(path) as archive:
        if archive.namelist() != sorted(files) or any(archive.read(k) != v for k, v in files.items()):
            raise ValueError('ZIP verification failed')
    (output / 'release-notes.md').write_text(notes, encoding='utf-8')
    print(path, summary)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='new directory, must not exist')
    parser.add_argument('--version', help='build a release ZIP instead of the site, e.g. v0.1.0')
    args = parser.parse_args()
    terms = read('LICENSE.md').decode('utf-8-sig')
    originals, palettes = catalog(terms)
    if args.version is None:
        stage(args.output, terms, originals)
    else:
        package(args.output, args.version, terms, originals, palettes)
