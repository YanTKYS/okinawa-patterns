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
  ['blossom', '紅型の花影', tiles, '沖縄', '紅型の鮮やかな彩りをヒントに、五弁の花と葉の枝を簡略化し、地色に沈む影をずらして重ねました。'],
  ['gettou', '月桃の葉脈', tiles, '沖縄', '餅を包む月桃の長い葉を斜めに行き違わせ、葉脈の流れと、間に垂れる蕾を描きました。'],
  ['bubbles', '琉球ガラスの泡', tiles, '沖縄', '色ガラスの中に閉じ込めた気泡を思い描き、大小の輪と光の点を緩やかな流れに浮かべました。'],
  ['brush', 'やちむんの筆あと', tiles, '沖縄', '焼物の絵付けの筆運びから、かすれる円弧、払い、点だけを取り出して組み合わせました。'],
  ['starsand', '星砂の浜', tiles, '沖縄', '浜に混じる星砂を、丸い腕の星形と色の違う砂粒に置き換え、向きを変えて散らしました。'],
  ['cane', 'サトウキビの節', tiles, '沖縄', '節の詰まった茎を高さをずらして並べ、白い筋の通る細い葉を反らせた縦の文様です。'],
  ['hibiscus', 'ハイビスカスの花', tiles, '沖縄', '波打つ五枚の花びらを風車のように重ね、花の外まで伸びる長いしべを弾むリズムにしました。'],
  ['citrus', 'シークヮーサーの実', tiles, '沖縄', '青い実と黄色い輪切り、小さな花と葉を交互に置き、爽やかな余白を残しました。'],
  ['kuba', 'クバの扇', tiles, '沖縄', '団扇や笠に使われるクバの葉から、放射状の折り目と尖った葉先を扇の形に整えました。'],
  ['shells', '貝殻の小径', tiles, '沖縄', '二枚貝、巻貝、丸い貝を、波打つ砂粒の道に沿って並べました。貝の種類は特定していません。'],
  ['goya', '島のゴーヤー', tiles, '沖縄', '粒の並ぶ実を斜めに連ね、輪切り、巻いたつる、黄色い花でつなぎました。食の話題にも使えます。'],
  ['rain', '島の雨音', tiles, '沖縄', '雨粒と短い線の傾きを揃え、ところどころに水の輪を広げた、静かな雨の日の文様です。'],
  ['seagrapes', '海ぶどうの粒', tiles, '沖縄', '弓なりの茎に連なる緑の粒を大きさを変えて重ね、深い海の色に浮かべました。'],
  ['adan', 'アダンの実', tiles, '沖縄', '海辺のアダンから、小さな面が集まる橙色の実と、剣のように伸びる葉を放射状に広げました。'],
  ['pineapple', '島のパイナップル', tiles, '沖縄', '果皮の菱形を格子に整え、立ち上がる葉と輪切りを交互に並べた、明るい果物の文様です。'],
  ['reeffish', 'サンゴ礁の魚たち', tiles, '沖縄', '輪郭と柄の違う四種の魚を同じ流れに乗せました。形と色は創作で、特定の種ではありません。'],
  ['turtle', 'ウミガメの遊泳', tiles, '沖縄', '真上から見た甲羅を六角の面に分け、ひれを広げて泳ぐ大小のウミガメを向かい合わせました。'],
  ['net', '漁網の格子', tiles, '沖縄', 'たるんだ網目を結び目でつなぎ、二色の浮きを斜めに散らしました。漁具の図解ではありません。'],
  ['kuina', 'ヤンバルクイナの散歩', tiles, '沖縄島北部', '赤いくちばしと足、白い縞の腹を持つ鳥を左右に歩かせ、足あととシダの葉を添えました。'],
  ['butterflies', 'オオゴマダラの舞', tiles, '沖縄', '白地に黒い斑の羽を大小に広げ、ゆったりとした軌跡と黄金色のさなぎを間に置きました。'],
  ['bougainvillea', 'ブーゲンビリアの彩り', tiles, '沖縄', '花びらのように見える三枚の苞を主役に、中心の小さな白い花まで描き分けました。'],
  ['bananas', '島バナナの房', tiles, '沖縄', '扇のように開く房の曲線に、裂け目の入った広い葉を組み合わせました。品種は特定していません。'],
  ['bamboo', '島の竹かご', tiles, '沖縄', '三方向の竹ひごを互い違いに通し、六角の目が続く編み地にしました。特定の民具の再現ではありません。'],
  ['pine', '琉球松の葉', tiles, '沖縄', '二本ずつの針葉を束ねて放射状に開き、枝と松ぼっくりでつなぎました。'],
  ['roof', '赤瓦の軒', bands, '沖縄', '丸瓦と漆喰のリズムを二重のアーチに。見出しの足元に添える細い帯です。'],
  ['knot', '大綱の結び', bands, '糸満', '糸満大綱引きで二本の綱が出会う様子を、色の違う二つの輪で表しました。'],
  ['race', '櫂の拍子', bands, '糸満', '糸満ハーレーの櫂がそろう瞬間から、斜線と舟形で拍子を刻む帯を作りました。'],
  ['flowerhat', '花笠の彩り', bands, '沖縄', '琉球舞踊の花笠から赤い花弁と波の色を借り、曲線の内側に上下交互に開かせました。'],
  ['strings', '三線の調べ', bands, '沖縄', '太さの異なる三本の線に、弾いた弦の震えと音の間を置きました。楽譜や特定の曲は表しません。'],
  ['paving', '琉球の石畳', bands, '沖縄', '不揃いな敷石を平らに敷き詰め、目地を透かせました。隙間の草が歩く道の気配を添えます。'],
  ['eisa', 'エイサーの拍子', bands, '沖縄', '大小の太鼓と撥を強弱の順に並べ、弾む線でつなぎました。特定の団体の衣装や紋は描いていません。'],
  ['banners', '旗頭の連なり', bands, '沖縄', '綱引きの場を彩る旗頭から、縦長の旗と飾り紐の揺れだけを借りました。文字や紋のない架空の旗です。'],
  ['lanterns', '祭りの灯り', bands, '沖縄', '緩く張った綱に丸と長形の灯りを吊るし、淡い光の輪を重ねた行事向けの帯です。'],
  ['shisa', 'シーサーの見守り', bands, '沖縄', '口を開いた顔と閉じた顔を交互に並べ、渦を巻くたてがみと屋根の縁で受けました。独自の図案です。'],
  ['sandals', '島ぞうりの足あと', bands, '沖縄', '脱いだぞうりの隣から、砂浜を歩く足あとが波に沿って続きます。夏の案内に添える帯です。'],
  ['market', '島の市場', bands, '沖縄', '縞の日よけの下に、果物と野菜を大きさの違うまま並べました。食育や催しの案内に使えます。'],
  ['soba', '沖縄そばの器', bands, '沖縄', '湯気の立つ器と箸を交互に並べ、麺の上に肉とかまぼこを載せました。食文化の紹介に使えます。'],
  ['karate', '空手の型', bands, '沖縄', '突きや蹴り、構えを簡潔な影で並べ、帯の色と動きの線で拍子を付けました。正式な型の図解ではありません。'],
  ['lighthouse', '島の灯台', bands, '沖縄', '左右へ伸びる灯台の光を、岩と波、海鳥でつなぎました。実在の灯台ではありません。'],
  ['lagoon', '帆の向こう', covers, '沖縄', 'サバニに着想を得た小舟を右下へ。空の左側に濃い文字でタイトルを入れられます。',
    { a4: '舟と島影を下端に寄せ、鳥の下から水平線の上までを本文のために空けました。', dark: false }],
  ['grove', 'フクギの木陰', covers, '沖縄', '集落を囲むフクギの緑を対角に配置しました。中央に濃い文字を載せてください。',
    { a4: 'フクギの葉を対角の余白にまとめ、中央に見出しや図表を置けるようにしました。', dark: false }],
  ['reef', '珊瑚の夜', covers, '沖縄', '枝分かれする珊瑚で夜の海を縁取りました。中央に白い文字を載せる構図です。',
    { a4: '珊瑚の枝を用紙の端に沿わせました。中央に見出しと本文を配置できます。 白い文字がおすすめです。', dark: true,
      variantNote: '枝分かれする珊瑚を明るい地色に描き直しました。中央に濃い文字を載せられます。' }],
  ['deigo', 'デイゴの季節', covers, '沖縄', '県花デイゴの赤い花房と枝を対角の端へ寄せました。中央の余白に濃い文字を載せられます。',
    { a4: 'デイゴの花房を右上と左下の端に収め、花びらを下端に散らしました。中央に本文を置けます。', dark: false }],
  ['shallows', 'サンゴ礁の浅瀬', covers, '沖縄', '砂浜からイノーを経て礁の外へ深まる海の色を、上空から見た層で描きました。中央に濃い文字を。',
    { a4: '砂浜を左上、礁の縁を右下に寄せ、浅瀬の明るい水面を本文のために空けました。', dark: false }],
  ['canefield', 'サトウキビ畑の風', covers, '沖縄', '畑の葉と穂を同じ向きになびかせ、空を広く取りました。空の部分に濃い文字を載せてください。',
    { a4: '畑と穂を下端に低く収め、雲の下から穂の上までを本文のために空けました。', dark: false }],
  ['sakura', '寒緋桜の春', covers, '沖縄', '下向きに咲く濃い桃色の花を上の枝から吊るし、花ごと落ちた姿を下端に置きました。中央に濃い文字を。',
    { a4: '花の枝を上端と左の余白に沿わせ、落ちた花を右下へ寄せました。中央に見出しと本文を置けます。', dark: false }],
  ['summercloud', '夏雲の空', covers, '沖縄', '右に高く立つ積雲と、下端に連なる雲の層で夏の空を描きました。青い部分に濃い文字を載せてください。',
    { a4: '雲の峰を右下の余白に収め、空の広い面を本文のために空けました。', dark: false }],
  ['moonhill', '月夜の丘', covers, '沖縄', '右上の月と、松の影を載せた丘の稜線で夜の余白を囲みました。中央に白い文字を載せる構図です。',
    { a4: '月を右上、丘と松を下端に収めました。中央に見出しと本文を配置できます。白い文字がおすすめです。', dark: true,
      variantNote: '月と丘を明るい地色に描き直しました。中央に濃い文字を載せられます。' }],
  ['mangrove', 'マングローブの水辺', covers, '沖縄', '左右の木が弓なりの根を水面へ下ろし、梢とともに河口の余白を囲みます。中央に濃い文字を。',
    { a4: '幹を左右の余白に立て、水面と根を下端に収めました。中央に見出しと本文を置けます。', dark: false }],
  ['ridges', '島の山並み', covers, '沖縄', '左から続く緑の稜線を重ね、谷に霧を挟みました。空の部分に濃い文字を載せてください。',
    { a4: '高い峰を左の余白に寄せ、稜線を下端へなだらかに続けました。空の面に本文を置けます。', dark: false }],
  ['village', '赤瓦の集落', covers, '沖縄', '高さの違う赤瓦の屋根を、石垣とフクギ、白い道で囲みました。架空の集落です。空に濃い文字を。',
    { a4: '屋根と石垣を下端に並べ、フクギを左右の余白に立てました。空の面に本文を置けます。', dark: false }],
  ['harbor', '糸満の港の朝', covers, '糸満', '糸満の港の暮らしに着想し、漁船と防波堤、朝日を描いた架空の港です。空に濃い文字を載せてください。',
    { a4: '漁船と岸壁を下端に収め、朝の空を本文のために広く空けました。', dark: false }],
  ['cape', '石灰岩の岬', covers, '沖縄', '切り立つ岩と波に削られたくぼみを左に寄せた、架空の岬です。空の部分に濃い文字を載せてください。',
    { a4: '崖を左の余白に立て、海と岩を下端に収めました。中央に見出しと本文を置けます。', dark: false }],
  ['peace', '平和の空', covers, '沖縄', '白い鳥が穏やかな空へ昇ります。平和学習や地域の資料に。左側の余白に濃い文字を載せられます。',
    { a4: '鳥の流れを右と下の余白に沿わせました。中央に見出しと本文を置けます。', dark: false }],
].map(([id, title, type, area, note, background]) => ({
  id, title, type, area, note, background, url: 'assets/' + id + '.svg'
}));

// ここから画面処理（配布ツールはこの行より前の定義を読み込む）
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
const save = select('#save');
const paper = select('#paper');
const paperSizes = { portrait: [2480, 3508], landscape: [3508, 2480] };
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
function makeSheet(root, { width, height, tileWidth, tileHeight }) {
  const doc = root.ownerDocument;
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
  return root;
}

function clearOutput() {
  revision++;
  png.disabled = true;
  png.textContent = 'PNGを保存';
  error.textContent = '';
  for (const url of new Set([art.src, save.href])) {
    if (url?.startsWith('blob:')) URL.revokeObjectURL(url);
  }
  sheet.removeAttribute('href');
  save.removeAttribute('href');
  art.removeAttribute('src');
}

async function loadDrawing(url, tone, id) {
  const response = await fetch(url);
  if (!response.ok) throw new Error('原本を読み込めませんでした。');
  const doc = new DOMParser().parseFromString(await response.text(), 'image/svg+xml');
  const root = doc.documentElement;
  if (root.localName !== 'svg' || !root.hasAttribute('viewBox')) {
    throw new Error('SVGを解析できませんでした。');
  }
  if (tone !== 'original') {
    const colors = new Map(palettes[id].map(([source, light, mono]) =>
      [source, tone === 'light' ? light : mono]));
    for (const node of root.querySelectorAll('[fill], [stroke]')) {
      for (const key of ['fill', 'stroke']) {
        const paint = node.getAttribute(key);
        if (!paint || paint === 'none') continue;
        if (!colors.has(paint)) throw new Error('配色の定義が見つかりません。');
        node.setAttribute(key, colors.get(paint));
      }
    }
  }
  return root;
}

function svgUrl(root) {
  const blob = new Blob([new XMLSerializer().serializeToString(root)], { type: 'image/svg+xml' });
  return URL.createObjectURL(blob);
}

function setDescription(tone, a4) {
  const { note, background } = current;
  let description = a4 ? background.a4 : note;
  if (background?.dark && tone !== 'original') {
    description = background.variantNote;
  }
  select('#description').textContent = description;
}

async function updatePreview() {
  clearOutput();
  const token = revision;
  const tiled = repeat.checked;
  const tone = select('[name=tone]:checked').value;
  const a4 = paper.value !== 'wide';
  const variant = tone !== 'original';
  const source = a4 ? `assets/a4/${current.id}-${paper.value}.svg` : current.url;
  const stem = current.id + (a4 ? '-a4-' + paper.value : '') + (variant ? '-' + tone : '');
  select('#layout').hidden = sheet.hidden = !tiled;
  select('#resolution').hidden = tiled || a4;
  select('#custom').hidden = preset.value !== 'custom';
  select('#a4').hidden = !(a4 || (tiled && ['2480x3508', '3508x2480'].includes(preset.value)));
  select('#percent').value = scale.value + '%';
  save.textContent = (tiled ? '単体の' : '') + (variant || a4 ? 'SVGを保存' : '原本SVGを保存');
  save.download = stem + '.svg';
  setDescription(tone, a4);

  try {
    if (!variant) save.href = source;
    // 同じ構図・配色は再利用し、敷き詰めの際だけ複製した図形を加工する。
    let drawing;
    if (variant || tiled) {
      if (current.drawingUrl !== source || current.tone !== tone) {
        drawing = await loadDrawing(source, tone, current.id);
        if (token !== revision) return;
        current.drawingUrl = source;
        current.tone = tone;
        current.drawing = drawing;
      } else {
        drawing = current.drawing;
      }
      if (variant) save.href = svgUrl(drawing);
    }
    if (tiled) {
      const dims = dimensions();
      sheet.download = `${stem}-repeat-${dims.width}x${dims.height}-${dims.percent}pct.svg`;
      art.src = svgUrl(makeSheet(drawing.cloneNode(true), dims));
    } else {
      art.src = save.href;
    }
    await art.decode();
    if (token !== revision) return;
    if (tiled) sheet.href = art.src;
    png.disabled = false;
  } catch (e) {
    if (token !== revision) return;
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
      : paperSizes[paper.value] ?? size.value.split('x').map(Number);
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
      : `${save.download.slice(0, -4)}-single-${width}x${height}.png`;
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
  save.href = item.url;
  save.download = item.id + '.svg';
  select('[value=original]').checked = true;
  paper.value = 'wide';
  select('#paperChoice').hidden = item.type !== covers;
  select('#a4').hidden = true;
  select('#tones').disabled = paper.disabled = true;
  repeat.parentElement.hidden = item.type !== tiles;
  repeat.checked = dark.checked = false;
  preview.classList.remove('dark');
  preset.selectedIndex = 0;
  scale.value = 200;
  select('#layout').hidden = sheet.hidden = true;
  select('#resolution').hidden = false;
  save.textContent = '原本SVGを保存';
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
  select('#tones').disabled = paper.disabled = repeat.disabled = png.disabled = false;
}

dark.onchange = () => preview.classList.toggle('dark', dark.checked);
select('#tones').onchange = paper.onchange = repeat.onchange = updatePreview;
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
    <a download href="${item.url}" aria-label="${item.title}のSVGをダウンロード" title="原本SVGをダウンロード">${downloadIcon}</a>`;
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
