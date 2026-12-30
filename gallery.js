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

function updatePreview() {
  preview.classList.toggle('dark', dark.checked);
  preview.classList.toggle('tile', repeat.checked);
}

function openItem(item) {
  select('#name').textContent = item.title;
  select('#meta').textContent = item.type + '　／　' + item.area;
  select('#description').textContent = item.note;
  select('#save').href = item.url;
  preview.style.backgroundImage = 'url(' + item.url + ')';
  repeat.parentElement.hidden = item.type !== tiles;
  repeat.checked = dark.checked = false;
  updatePreview();
  viewer.showModal();
}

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
    select('output').textContent = document.querySelectorAll('article:not([hidden])').length + ' 点';
  };
  select('#filters').append(filter);
}
select('#filters button').click();
select('#about').onclick = () => select('#info').showModal();
dark.onchange = repeat.onchange = updatePreview;
