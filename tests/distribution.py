"""Build both outputs in fresh directories and inspect them without publishing."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET
from zipfile import ZipFile


def build(path, *args, success=True):
    result = subprocess.run([sys.executable, 'tools/distribute.py', path, *args],
                            capture_output=True, text=True)
    assert (result.returncode == 0) == success, result


def paths(root):
    return {p.relative_to(root) for p in root.rglob('*') if p.is_file()}


with TemporaryDirectory() as tmp:
    root = Path(tmp)
    site, release, unpacked = root / 'okinawa-patterns', root / 'release', root / 'unpacked'
    build(site)
    # Exercise the preflight checks in an isolated copy of the gallery.
    fixture = root / 'invalid'
    shutil.copytree(site, fixture)
    source = (fixture / 'gallery.js').read_text()
    for key, message in [('a4', 'Missing a4'), ('dark', 'Missing background dark flag'),
                         ('variantNote', 'Missing variantNote')]:
        broken = source.replace(key + ':', 'omitted:', 1)
        (fixture / 'gallery.js').write_text(broken)
        result = subprocess.run([sys.executable, Path('tools/distribute.py').resolve(), root / 'output'],
                                cwd=fixture, capture_output=True, text=True)
        assert result.returncode and message in result.stderr, result
        assert not (root / 'output').exists()

    build(site, success=False)  # never mix an old stage with a new one
    for invalid in ['0.1.0', 'v0.01.0', 'v1.2.3/extra', 'v0.1.0\n']:
        build(release, '--version', invalid, success=False)
        assert not release.exists()
    build(release, '--version', 'v0.1.0')
    build(root / 'repeat', '--version', 'v0.1.0')
    name = 'okinawa-patterns-v0.1.0-svg.zip'
    assert (release / name).read_bytes() == (root / 'repeat' / name).read_bytes()

    mark = Path('assets/mark.svg')
    originals = set(Path('assets').rglob('*.svg')) - {mark}
    texts = {Path('LICENSES/CC0-1.0.txt'), Path('LICENSES/MIT.txt')}
    samples = set(Path('docs/samples').iterdir())
    public = {Path(p) for p in ('index.html', 'license.html', 'gallery.js', 'gallery.css', 'palettes.js')}
    preview = Path('docs/social-preview.png')
    assert (site / preview).read_bytes() == preview.read_bytes()
    assert paths(site) == {preview} | originals | texts | samples | public | {mark, Path('LICENSE.md')}
    with ZipFile(release / name) as archive:
        archive.extractall(unpacked)
    assert 'docs/social-preview.html' in (site / 'LICENSE.md').read_text()
    assert 'docs/social-preview.html' not in (unpacked / 'LICENSE.md').read_text()
    variants = {p.with_stem(p.stem + suffix) for p in originals for suffix in ('-light', '-mono')}
    assert paths(unpacked) == originals | variants | texts | {Path('README.md'), Path('LICENSE.md')}
    for path in originals | texts:
        assert (unpacked / path).read_bytes() == (site / path).read_bytes() == path.read_bytes()
    # Independently substitute paints in one pass and compare canonical XML.
    # A sequence of replacements can accidentally recolor an earlier result.
    script = Path('palettes.js').read_bytes() + b'\nconsole.log(JSON.stringify(palettes));'
    palettes = json.loads(subprocess.check_output(['node', '-'], input=script))
    for path in originals:
        slug = re.sub(r'-(portrait|landscape)$', '', path.stem)
        for column, tone in enumerate(('light', 'mono'), 1):
            colors = {row[0]: row[column] for row in palettes[slug]}
            svg = re.sub(r'#[a-f0-9]{6}', lambda m: colors[m[0]], path.read_text())
            variant = unpacked / path.with_stem(f'{path.stem}-{tone}')
            assert ET.canonicalize(svg) == ET.canonicalize(from_file=variant), variant
    for doc in unpacked.glob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
            assert (unpacked / target).is_file(), target
    print(f'PASS: {len(paths(site))} site files, {len(originals)} originals, {len(variants)} variants, reproducible ZIP')
