// 同じ分類の順序が一覧での表示順。ID は SVG のファイル名に対応する。
const tiles = '文様';
const bands = '罫線・帯';
const covers = '背景';
const items = [
  ['breeze', '花ブロックの風', tiles, '沖縄', '風を通す壁の開口を、四方に広がる花弁と小さな光の粒に置き換えました。'],
  ['current', '潮のうねり', tiles, '沖縄', '浅瀬の潮の流れを四本の曲線で束ね、波の頂点を半周期ずつずらしました。'],
  ['indigo', '藍のかすり', tiles, '沖縄・八重山', 'ミンサーの藍と絣のゆらぎから、長さの異なる糸を束ねた菱形を作りました。'],
  ['stone', '石積みの間', tiles, '沖縄', '琉球石灰岩の小さなくぼみと、石と石の間に落ちる影を不揃いな多角形で表しました。'],
  ['goggles', 'ミーカガンの輪', tiles, '糸満', '糸満の水中眼鏡から、二つのレンズと紐だけを取り出し、水中の光を加えました。'],
  ['fiber', '芭蕉の交差', tiles, '沖縄', '芭蕉布の植物繊維をヒントに、若葉色の帯を交互に重ねました。'],
  ['roof', '赤瓦の軒', bands, '沖縄', '丸瓦と漆喰のリズムを二重のアーチに。見出しの足元に添える細い帯です。'],
  ['knot', '大綱の結び', bands, '糸満', '糸満大綱引きで二本の綱が出会う様子を、色の違う二つの輪で表しました。'],
  ['race', '櫂の拍子', bands, '糸満', '糸満ハーレーの櫂がそろう瞬間から、斜線と舟形で拍子を刻む帯を作りました。'],
  ['lagoon', '帆の向こう', covers, '沖縄', 'サバニに着想を得た小舟を右下へ。空の左側に濃い文字でタイトルを入れられます。'],
  ['grove', 'フクギの木陰', covers, '沖縄', '集落を囲むフクギの緑を対角に配置しました。中央に濃い文字を載せてください。'],
  ['reef', '珊瑚の夜', covers, '沖縄', '枝分かれする珊瑚で夜の海を縁取りました。中央に白い文字を載せる構図です。'],
].map(([id, title, type, area, note]) => ({
  id, title, type, area, note, url: 'assets/' + id + '.svg'
}));

const select = selector => document.querySelector(selector);
const viewer = select('#viewer');
const preview = select('#preview');
const repeat = select('#repeat');
const dark = select('#dark');
const downloadIcon = `<svg width="20" height="20" viewBox="0 0 24 24" fill="none"
  stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
  <path d="M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5"/></svg>`;

const art = select('#art');
const preset = select('#preset');
const scale = select('#scale');
const size = select('#size');
const widthInput = select('#width');
const heightInput = select('#height');
const sheet = select('#sheet');
const png = select('#png');
const error = select('#error');
let current;
// 読み込み中に設定が変わった場合、古いプレビューや保存処理を破棄する。
let revision = 0;

function dimensions() {
  const width = widthInput.valueAsNumber;
  const height = heightInput.valueAsNumber;
  const percent = scale.valueAsNumber;
  if (!widthInput.validity.valid || !heightInput.validity.valid) {
    throw new Error('幅と高さは16〜4096の整数で指定してください。');
  }
  if (width * height > 12000000) {
    throw new Error('幅と高さの積が1,200万画素以下になるようにしてください。');
  }
  if (!scale.validity.valid || !Number.isFinite(percent)) {
    throw new Error('文様の大きさは50〜400%で指定してください。');
  }
  const tileWidth = current.width * percent / 100;
  const tileHeight = current.height * percent / 100;
  if (Math.ceil(width / tileWidth) * Math.ceil(height / tileHeight) > 4096) {
    throw new Error('反復は端を含め4,096枚までです。文様を大きくするか、出力サイズを小さくしてください。');
  }
  return { width, height, tileWidth, tileHeight, percent };
}

// 原本の描画要素だけを一度格納し、左上を基点に同じ比率で反復する。
function makeSheet(source, { width, height, tileWidth, tileHeight }) {
  const doc = new DOMParser().parseFromString(source, 'image/svg+xml');
  const root = doc.documentElement;
  if (root.localName !== 'svg' || !root.hasAttribute('viewBox')) {
    throw new Error('文様のSVGを解析できませんでした。');
  }
  const pattern = doc.createElementNS(root.namespaceURI, 'pattern');
  pattern.id = 'tile';
  pattern.setAttribute('patternUnits', 'userSpaceOnUse');
  pattern.setAttribute('width', tileWidth);
  pattern.setAttribute('height', tileHeight);
  pattern.setAttribute('viewBox', root.getAttribute('viewBox'));
  pattern.append(...root.children);

  const defs = doc.createElementNS(root.namespaceURI, 'defs');
  defs.append(pattern);
  const rect = doc.createElementNS(root.namespaceURI, 'rect');
  rect.setAttribute('width', width);
  rect.setAttribute('height', height);
  rect.setAttribute('fill', 'url(#tile)');
  root.setAttribute('width', width);
  root.setAttribute('height', height);
  root.setAttribute('viewBox', `0 0 ${width} ${height}`);
  // 全文様の先頭の矩形は地色。PDFでタイルの境界に紙の色が透けるのを抑える。
  const base = rect.cloneNode();
  base.setAttribute('fill', pattern.querySelector('rect').getAttribute('fill'));
  root.replaceChildren(defs, base, rect);
  return new Blob([new XMLSerializer().serializeToString(root)], { type: 'image/svg+xml' });
}

function clearOutput() {
  revision++;
  png.disabled = true;
  png.textContent = 'PNGを保存';
  error.textContent = '';
  if (art.src.startsWith('blob:')) URL.revokeObjectURL(art.src);
  sheet.removeAttribute('href');
  art.removeAttribute('src');
}

async function loadTile(url) {
  const response = await fetch(url);
  if (!response.ok) throw new Error('文様の原本を読み込めませんでした。');
  return response.text();
}

async function updatePreview() {
  clearOutput();
  const token = revision;
  const tiled = repeat.checked;
  select('#layout').hidden = sheet.hidden = !tiled;
  select('#resolution').hidden = tiled;
  select('#custom').hidden = preset.value !== 'custom';
  select('#a4').hidden = preset.value === 'custom' || preset.value === '1920x1080';
  select('#percent').value = scale.value + '%';
  select('#save').textContent = tiled ? '単体の原本SVGを保存' : '原本SVGを保存';

  try {
    if (tiled) {
      const dims = dimensions();
      current.source ??= loadTile(current.url);
      const source = await current.source;
      if (token !== revision) return;
      const url = URL.createObjectURL(makeSheet(source, dims));
      sheet.download = `${current.id}-repeat-${dims.width}x${dims.height}-${dims.percent}pct.svg`;
      art.src = url;
    } else {
      art.src = current.url;
    }
    await art.decode();
    if (token !== revision) return;
    if (tiled) sheet.href = art.src;
    png.disabled = false;
  } catch (e) {
    if (token !== revision) return;
    current.source = null;
    error.textContent = e.name === 'Error' ? e.message : '画像の読み込みに失敗しました。ページを再読み込みしてください。';
  }
}

async function savePng() {
  const token = revision;
  png.disabled = true;
  png.textContent = '生成中…';
  error.textContent = '';
  const canvas = document.createElement('canvas');
  try {
    const [width, height] = repeat.checked
      ? [art.naturalWidth, art.naturalHeight]
      : size.value.split('x').map(Number);
    canvas.width = width;
    canvas.height = height;
    // プレビューの背景色を含めず、表示中のSVGだけを原寸で描画する。
    canvas.getContext('2d').drawImage(art, 0, 0, width, height);
    const blob = await new Promise(resolve => canvas.toBlob(resolve, 'image/png'));
    if (token !== revision) return;
    if (!blob) throw new Error();
    const link = document.createElement('a');
    link.href = URL.createObjectURL(blob);
    link.download = repeat.checked
      ? sheet.download.replace(/\.svg$/, '.png')
      : `${current.id}-single-${width}x${height}.png`;
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 30000);
  } catch {
    if (token === revision) error.textContent = 'PNGを生成できませんでした。サイズを小さくして再度お試しください。';
  } finally {
    canvas.width = 0;
    if (token === revision) {
      png.disabled = false;
      png.textContent = 'PNGを保存';
    }
  }
}

function setPreset() {
  if (preset.value !== 'custom') {
    [widthInput.value, heightInput.value] = preset.value.split('x');
  }
  updatePreview();
}

async function openItem(item) {
  clearOutput();
  const token = revision;
  select('#name').textContent = item.title;
  select('#meta').textContent = item.type + '　／　' + item.area;
  select('#description').textContent = item.note;
  select('#save').href = item.url;
  repeat.parentElement.hidden = item.type !== tiles;
  repeat.checked = dark.checked = false;
  preview.classList.remove('dark');
  preset.selectedIndex = 0;
  scale.value = 200;
  select('#layout').hidden = sheet.hidden = true;
  select('#resolution').hidden = false;
  select('#save').textContent = '原本SVGを保存';
  size.replaceChildren();
  repeat.disabled = true;
  viewer.showModal();
  viewer.scrollTop = 0;
  art.src = item.url;
  try {
    await art.decode();
  } catch {
    if (token === revision) error.textContent = '原本を読み込めませんでした。ページを再読み込みしてください。';
    return;
  }
  if (token !== revision) return;
  const width = art.naturalWidth;
  const height = art.naturalHeight;
  current = { ...item, width, height };
  const widths = item.type === tiles ? [width, width * 4, width * 8] : [1920, 3840];
  for (const w of widths) {
    const h = w * height / width;
    size.add(new Option(`${w} × ${h} px`, `${w}x${h}`));
  }
  size.selectedIndex = item.type === tiles ? 1 : 0;
  [widthInput.value, heightInput.value] = preset.value.split('x');
  repeat.disabled = png.disabled = false;
}

dark.onchange = () => preview.classList.toggle('dark', dark.checked);
repeat.onchange = updatePreview;
preset.onchange = setPreset;
widthInput.oninput = heightInput.oninput = scale.oninput = updatePreview;
png.onclick = savePng;
viewer.onclose = () => { if (!viewer.open) clearOutput(); };

for (const item of items) {
  const card = document.createElement('article');
  card.dataset.type = item.type;
  card.innerHTML = `<button aria-haspopup="dialog">
    <span class="sample" style="background-image:url(${item.url})"></span>
    <span class="caption">${item.title}<small>${item.type}</small></span>
    </button>
    <a download href="${item.url}" aria-label="${item.title}のSVGをダウンロード" title="試作SVGをダウンロード">${downloadIcon}</a>`;
  card.querySelector('button').onclick = () => openItem(item);
  select('#gallery').append(card);
}

for (const type of ['すべて', tiles, bands, covers]) {
  const filter = document.createElement('button');
  filter.textContent = type;
  filter.onclick = () => {
    for (const button of select('#filters').children) {
      button.setAttribute('aria-pressed', button === filter);
    }
    for (const card of select('#gallery').children) {
      card.hidden = type !== 'すべて' && card.dataset.type !== type;
    }
    select('.toolbar output').textContent = document.querySelectorAll('article:not([hidden])').length + ' 点';
  };
  select('#filters').append(filter);
}
select('#filters button').click();
select('#about').onclick = () => select('#info').showModal();
