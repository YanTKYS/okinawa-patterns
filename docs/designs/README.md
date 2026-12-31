# アイコンと文様を組み合わせた紙面見本

[沖縄アイコン](https://github.com/YanTKYS/okinawa-icons)と沖縄文様集の素材を、広報・行政資料・発表資料に組み込んだ11案です。文字はSVGの中で編集できます。

![A4縦6案、A4横1案、16:9の4案の一覧](overview.png)

町名、行事、日時、電話番号、数値はすべて架空です。自治体や団体の公式な制作物ではなく、市町村章やロゴ、実在の写真・地図は使っていません。

## 用途から選ぶ

| 番号 | 見本（編集用SVG） | 方向性 | 向いている用途 | 寸法 | 画像 |
| --- | --- | --- | --- | --- | --- |
| 01 | [広報誌の表紙　港の朝](01-newsletter-cover.svg) | 地域文化 | 広報誌・季刊誌の表紙 | A4縦 | [完成形](preview/01-newsletter-cover.png)・[文字なし](background/01-newsletter-cover.png) |
| 02 | [まち歩きパンフレットの表紙](02-town-walk-cover.svg) | 地域文化 | 観光・まち歩き・文化財のパンフレット | A4縦 | [完成形](preview/02-town-walk-cover.png)・[文字なし](background/02-town-walk-cover.png) |
| 03 | [窓口案内　受付時間の変更](03-counter-notice.svg) | 行政向け | 窓口・制度変更のお知らせ | A4縦 | [完成形](preview/03-counter-notice.png)・[文字なし](background/03-counter-notice.png) |
| 04 | [夏まつりの告知](04-summer-festival.svg) | 地域文化 | 祭り・催しの告知 | A4縦 | [完成形](preview/04-summer-festival.png)・[文字なし](background/04-summer-festival.png) |
| 05 | [防災チラシ　台風への備え](05-typhoon-checklist.svg) | 行政向け | 防災・健康・暮らしの啓発チラシ | A4縦 | [完成形](preview/05-typhoon-checklist.png)・[文字なし](background/05-typhoon-checklist.png) |
| 06 | [給食だより](06-school-lunch.svg) | 学校向け | 学校・保育・食育のおたより | A4縦 | [完成形](preview/06-school-lunch.png)・[文字なし](background/06-school-lunch.png) |
| 07 | [講座の修了証](07-certificate.svg) | 学校・生涯学習 | 講座・催しの修了証、感謝状 | A4横 | [完成形](preview/07-certificate.png)・[文字なし](background/07-certificate.png) |
| 08 | [業務報告の表紙](08-report-cover.svg) | 行政向け | 庁内報告・計画説明の表紙 | 16:9 | [完成形](preview/08-report-cover.png)・[文字なし](background/08-report-cover.png) |
| 09 | [業務報告の本文　3つの取り組み](09-report-body.svg) | 行政向け | 報告・説明資料の本文（要点3つ） | 16:9 | [完成形](preview/09-report-body.png)・[文字なし](background/09-report-body.png) |
| 10 | [工芸を紹介する発表の表紙](10-craft-cover.svg) | 地域文化 | 文化・工芸・観光の発表表紙 | 16:9 | [完成形](preview/10-craft-cover.png)・[文字なし](background/10-craft-cover.png) |
| 11 | [環境調査の本文　山から海へ](11-nature-flow.svg) | 学習・環境 | 環境・教育資料の本文（流れの説明） | 16:9 | [完成形](preview/11-nature-flow.png)・[文字なし](background/11-nature-flow.png) |

- **編集用SVG**　A4は210×297mm（横は297×210mm）、16:9は338.667×190.5mm。外部のファイルや通信を使わず、オフラインで開けます。
- **完成形**　仕上がりを確かめるための縮小画像です。
- **文字なし**　文字を除き、文様・枠・アイコンだけを残した画像です。A4は1654×2339px（200dpi相当）、16:9は1920×1080px。

## 差し替え方

**文字を自分のソフトで入れる**　Word、PowerPointや、背景画像を指定できるツールでは「文字なし」のPNGを背景に置き、上にテキストを重ねます。枠や表の位置は完成形の画像に合わせてください。

**SVGの文字を直す**　InkscapeなどのSVG編集ソフトで開き、文字を選んで書き換えます。テキストエディターでも `<text>` の中身を直せます。改行した文章は1行ずつ `<tspan>` に分かれ、自動では折り返しません。

**図案を入れ替える**　次の名前のグループに分けてあります。不要なグループは丸ごと消せます。

| グループ | 内容 |
| --- | --- |
| `background` | 地色、文様、背景画 |
| `panels` | 枠、表、色面 |
| `bands` | 罫線・帯 |
| `icons` | アイコン |
| `text` | すべての文字 |

文様は `<defs>` の `pattern-…` に1枚分だけ入り、塗りとして繰り返します。素材を含む要素には、参照元を示す `data-source` を付けています。

**書体**　フォントは埋め込んでいません。BIZ UDPゴシックとBIZ UDP明朝を優先し、ない場合は別の日本語書体で表示します。書体が変わると、太さや字幅、明朝とゴシックの別が見本と変わることがあります。配布前にPDFやPNGへ書き出すと、見え方を固定できます。

## 使った素材

沖縄文様集は [`v0.4.0`](https://github.com/YanTKYS/okinawa-patterns/tree/v0.4.0)、沖縄アイコンは [`v0.4.0`](https://github.com/YanTKYS/okinawa-icons/tree/v0.4.0) を参照しました。図形は原本のままで、文様の配色は配色表の原色・淡色、単色アイコンの色は紙面に合わせて指定しています。

| 番号 | 沖縄文様集 | 沖縄アイコン |
| --- | --- | --- |
| 01 | `harbor`（原色・A4縦） | `maguro` `sabani` `okinawa-soba`（Color） |
| 02 | `breeze`（原色）、`roof`（原色） | `akagawara-roof` `hana-block` `ryukyu-stone-wall` `shisa`（Color） |
| 03 | `indigo`（淡色）、`roof`（淡色） | `hana-block`（Outline） |
| 04 | `moonhill`（原色・A4縦）、`lanterns`（原色） | `eisa` `paranku` `taco-rice`（Color） |
| 05 | `rain`（原色） | `ryukyu-stone-wall` `fukugi` `akagawara-roof`（Solid） |
| 06 | `citrus`（淡色）、`market`（原色） | `sugarcane` `beni-imo`（Color） |
| 07 | `gettou`（淡色）、`flowerhat`（原色） | `deigo`（Color） |
| 08 | `indigo`（原色）、`strings`（淡色） | `hana-block`（Outline） |
| 09 | `indigo`（原色） | `ryukyu-stone-wall` `itoman-tug-of-war` `hare-boat`（Solid） |
| 10 | `brush`（原色） | `yachimun` `ryukyu-glass` `bingata` `bashofu` `yaeyama-minsa`（Color） |
| 11 | `ridges`（淡色） | `okinawa-rail` `yaeyama-hirugi` `adan` `coral`（Color） |

「防災チラシ」の石垣・屋敷林・赤瓦屋根と、「業務報告の本文」の石垣・大綱引き・ハーレー舟は、内容をたとえた装飾です。防災用の図記号や、手順を示す記号ではありません。

## 利用条件

| 対象 | 条件 |
| --- | --- |
| 紙面見本11案（編集用SVG、完成形PNG、文字なしPNG、一覧画像） | [CC0 1.0](../../LICENSES/CC0-1.0.txt)。配置と架空の文章も含め、商用利用・改変・無記名での利用ができます |
| 使った個々の素材 | CC0 1.0。原本と条件は [沖縄文様集](../../LICENSE.md)、[沖縄アイコン](https://github.com/YanTKYS/okinawa-icons/blob/v0.4.0/LICENSE.md) を参照 |
| この案内文 | [MIT](../../LICENSES/MIT.txt) |

管理者が実際に処分できる権利に限ります。表示に使う書体、利用者が加えた文字・写真、第三者の権利は対象外です。詳しくは [配布条件](../../LICENSE.md) と [権利の記録](../rights.md#designs) をご覧ください。

実際に使うときは、「架空の内容で作った見本です」の注記と架空の内容を差し替えてください。自治体や団体の公式・公認の素材と誤解される使い方はお控えください。これはお願いであり、CC0の追加条件ではありません。

ギャラリーと素材の配布ZIPには含まれません。

## 確認した範囲

- Chromiumで描画し、文字の欠け・はみ出し・重なりがないことを確認しました。書体を3種類に替えた場合も、はみ出しと重なりはありませんでした。文字と背景の明暗差は、全行で4.5:1以上です（文字の範囲内で明暗差の小さい側から5%の位置の値）。
- LibreOffice Impressに全案のSVG、完成形、文字なしのPNGを画像として配置し、PDFに出力して図柄が揃うことを確認しました。
- Microsoft Office、Inkscape、庁内端末での表示と編集、紙への印刷は確認していません。
