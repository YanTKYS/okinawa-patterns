# 沖縄文様集の配布条件案（未承認・未発効）

**現在は研究試作で、配布条件は未確定です。この文書と同梱の条文は検討用です。現時点でCC0による権利放棄もMITによる利用許諾も行っていません。** ギャラリーからの保存は試作確認用です。

[Issue #9](https://github.com/YanTKYS/okinawa-patterns/issues/9) に基づく案です。管理者が処分権限と適用範囲を確認し、明示的に承認した後に正式表示へ切り替えます。[調査と承認状況](docs/rights.md#approval)も参照してください。

## 素材と出力画像の候補

[CC0 1.0 Universal の全文](LICENSES/CC0-1.0.txt) を適用する案です。対象を下表の12題材に限定し、商用利用・改変・無記名での利用を妨げる独自の条件は加えない方針です。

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

- **単体54通り**。原本12点とA4縦横6構図のそれぞれに原色・淡色・単色があります。原本と、ギャラリーで生成した全配色・構図のSVGおよびPNGを含める案です。
- **敷き詰め**。文様6点の全配色について、寸法や密度を問わず、出力したSVGとPNGを含める案です。SVG内の反復用記述（`pattern` など）も画像の一部に含める方針です。
- **出力見本**。[潮のうねりのSVG](docs/samples/current-repeat-1920x1080-200pct.svg) と[同じ設定のPNG](docs/samples/current-repeat-1920x1080-200pct.png) は、生成画像と同じ扱いを予定しています。

## コード・文書の候補

[MIT License の全文（名義・年は未記入）](LICENSES/MIT.txt) を次の自作部分に適用する案です。著作権表示の候補は `Copyright (c) 2026 YanTKYS` です。

- `index.html`、`gallery.css`、`gallery.js`、`palettes.js` の実装と `tests/` のテスト
- README、設計資料、調査記録などの文章・表、題材の説明やメタデータ、配色表の記述

MIT採用時は、コード等の複製物または実質的部分に著作権表示と許諾表示を含める必要があります。配色や反復を生成するプログラムと、生成された画像を区別し、画像だけを使う場合にプログラムのMIT表示を求めない方針です。

## 対象外とする範囲

- サイト印（[assets/mark.svg](assets/mark.svg)、ヘッダー・favicon）と識別用の名称。サイト印と「花ブロックの風」に共通する図形について、素材の利用に別の著作権上の制限を加える意図はありません。
- `docs/` 直下の合成見本（`docs/*.png`。一覧、スライド使用例、出力画面、配色比較、紙面例）。合成画像全体と、そこに使われた個々の素材や `docs/samples/` の出力見本とは扱いを分けます。
- 利用者が加えた文字・写真等、第三者の著作物・引用・標章・フォント・外部ツール・参照資料、ライセンス原文そのもの。各権利者の条件や法令に従います。

AI支援による制作物を含め、対象は管理者が実際に処分できる権利の範囲に限ります。権利の存在・帰属や第三者の権利を侵害しないことを保証しません。特許権・商標権や公的な認定を与えるものではありません。

## 公式性に関するお願い

沖縄文様集は非公式の創作です。自治体・関係団体の公認や伝統意匠の正確な復元と誤解される表現はお控えください。これはお願いであり、CC0への追加条件にはしない方針です。
