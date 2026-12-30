# 沖縄文様集の配布条件

**適用開始は、管理者（YanTKYS）本人が [PR #10](https://github.com/YanTKYS/okinawa-patterns/pull/10) を `main` にマージした時点です。** それまでは、この文書と同梱の条文によるCC0の権利放棄・補完的な許諾も、MITの利用許諾も発効しません。

[Issue #11](https://github.com/YanTKYS/okinawa-patterns/issues/11) で追加した12題材（下表の「追加」）には、追加のPRが `main` にマージされた時点から同じ条件を適用します。

以下はその時点から適用する条件です。AI支援による制作物を含め、管理者が実際に処分できる権利に限ります。[調査記録と適用の経緯](docs/rights.md#approval)も参照してください。

## 素材と出力画像（CC0 1.0）

下表の24題材とその出力に [CC0 1.0 Universal](LICENSES/CC0-1.0.txt) を適用します。商用利用・改変・無記名での利用ができ、独自の条件は加えません。

| 素材ID | 題材と原本SVG | 分類 | 構図 |
| --- | --- | --- | --- |
| `breeze` | [花ブロックの風](assets/breeze.svg) | 文様 | タイル |
| `current` | [潮のうねり](assets/current.svg) | 文様 | タイル |
| `indigo` | [藍のかすり](assets/indigo.svg) | 文様 | タイル |
| `stone` | [石積みの間](assets/stone.svg) | 文様 | タイル |
| `goggles` | [ミーカガンの輪](assets/goggles.svg) | 文様 | タイル |
| `fiber` | [芭蕉の交差](assets/fiber.svg) | 文様 | タイル |
| `roof` | [赤瓦の軒](assets/roof.svg) | 罫線・帯 | 横帯 |
| `knot` | [大綱の結び](assets/knot.svg) | 罫線・帯 | 横帯 |
| `race` | [櫂の拍子](assets/race.svg) | 罫線・帯 | 横帯 |
| `lagoon` | [帆の向こう](assets/lagoon.svg) | 背景 | 16:9・[A4縦](assets/a4/lagoon-portrait.svg)・[A4横](assets/a4/lagoon-landscape.svg) |
| `grove` | [フクギの木陰](assets/grove.svg) | 背景 | 16:9・[A4縦](assets/a4/grove-portrait.svg)・[A4横](assets/a4/grove-landscape.svg) |
| `reef` | [珊瑚の夜](assets/reef.svg) | 背景 | 16:9・[A4縦](assets/a4/reef-portrait.svg)・[A4横](assets/a4/reef-landscape.svg) |
| `blossom` | [紅型の花影](assets/blossom.svg) | 文様（追加） | タイル |
| `gettou` | [月桃の葉脈](assets/gettou.svg) | 文様（追加） | タイル |
| `bubbles` | [琉球ガラスの泡](assets/bubbles.svg) | 文様（追加） | タイル |
| `brush` | [やちむんの筆あと](assets/brush.svg) | 文様（追加） | タイル |
| `starsand` | [星砂の浜](assets/starsand.svg) | 文様（追加） | タイル |
| `cane` | [サトウキビの節](assets/cane.svg) | 文様（追加） | タイル |
| `flowerhat` | [花笠の彩り](assets/flowerhat.svg) | 罫線・帯（追加） | 横帯 |
| `strings` | [三線の調べ](assets/strings.svg) | 罫線・帯（追加） | 横帯 |
| `paving` | [琉球の石畳](assets/paving.svg) | 罫線・帯（追加） | 横帯 |
| `deigo` | [デイゴの季節](assets/deigo.svg) | 背景（追加） | 16:9・[A4縦](assets/a4/deigo-portrait.svg)・[A4横](assets/a4/deigo-landscape.svg) |
| `shallows` | [サンゴ礁の浅瀬](assets/shallows.svg) | 背景（追加） | 16:9・[A4縦](assets/a4/shallows-portrait.svg)・[A4横](assets/a4/shallows-landscape.svg) |
| `canefield` | [サトウキビ畑の風](assets/canefield.svg) | 背景（追加） | 16:9・[A4縦](assets/a4/canefield-portrait.svg)・[A4横](assets/a4/canefield-landscape.svg) |

- **単体108通り**。原本24点とA4縦横12構図のそれぞれに原色・淡色・単色があります。原本と、ギャラリーで生成した全配色・構図のSVGおよびPNGが対象です。
- **敷き詰め**。文様12点の全配色について、寸法や密度を問わず、出力したSVGとPNGが対象です。SVG内の反復用記述（`pattern` など）も画像の一部として対象に含みます。
- **出力見本**。[潮のうねりのSVG](docs/samples/current-repeat-1920x1080-200pct.svg) と[同じ設定のPNG](docs/samples/current-repeat-1920x1080-200pct.png) は、生成画像と同じ扱いです。

## コード・文書（MIT）

次の自作部分に [MIT License](LICENSES/MIT.txt) を適用します。著作権表示は `Copyright (c) 2026 YanTKYS` です。

- `index.html`、`gallery.css`、`gallery.js`、`palettes.js` の実装と `tests/` のテスト
- README、設計資料、調査記録などの文章・表、題材の説明やメタデータ、配色表の記述

対象となるコード等の複製物または実質的部分に著作権表示と許諾表示を含める必要があります。生成画像だけを使う場合、配色・反復を生成するプログラムのMIT表示は不要です。

## 対象外とする範囲

- サイト印（[assets/mark.svg](assets/mark.svg)、ヘッダー・favicon）と識別用の名称。サイト印と「花ブロックの風」に共通する図形について、素材の利用に別の著作権上の制限を加えません。
- `docs/` 直下の合成見本（`docs/*.png`。一覧、スライド使用例、出力画面、配色比較、紙面例）。合成画像全体と、そこに使われた個々の素材や `docs/samples/` の出力見本とは扱いを分けます。
- 利用者が加えた文字・写真等、第三者の著作物・引用・標章・フォント・外部ツール・参照資料、ライセンス原文そのもの。各権利者の条件や法令に従います。

権利の存在・帰属や第三者の権利を侵害しないことを保証しません。特許権・商標権や公的な認定を与えるものではありません。

## 公式性に関するお願い

沖縄文様集は非公式の創作です。自治体・関係団体の公認や伝統意匠の正確な復元と誤解される表現はお控えください。これはお願いであり、CC0の追加条件ではありません。
