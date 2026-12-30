# 沖縄文様集の公開と配布

2026年12月30日に[ギャラリー](https://yantkys.github.io/okinawa-patterns/)を公開し、初回リリース [v0.1.0](https://github.com/YanTKYS/okinawa-patterns/releases/tag/v0.1.0) に素材ZIPを添付しました。配布先を案内するときは、[最新リリース](https://github.com/YanTKYS/okinawa-patterns/releases/latest)へのリンクを使います。

## 更新時の手順

レビューを終えて `main` にマージした後、[Actions](https://github.com/YanTKYS/okinawa-patterns/actions) から必要な処理だけを手動で実行します。マージやPRの作成だけで公開されることはありません。

1. **サイトを公開 → Run workflow** で `main` を選びます。完了後、[ギャラリー](https://yantkys.github.io/okinawa-patterns/) の一覧・保存・利用条件を確認します。
2. **リリースを作成 → Run workflow** で `main` を選び、未使用の版番号を `v数字.数字.数字` の形式で入力します。両方の処理を同じ版に揃えるときは、間にマージを挟まず、実行履歴のコミットを照合します。
3. [Releases](https://github.com/YanTKYS/okinawa-patterns/releases) で作成した版を開き、タグの対象コミット、説明、Assets の `okinawa-patterns-<版番号>-svg.zip` を確認します。GitHub標準の Source code はリポジトリ全体です。

各処理は実行時の `main` のコミットを使います。サイトは公開用ディレクトリのみを配信します。リリースは読取専用ジョブで検証したZIPと説明を引き継ぎ、書込ジョブで注釈付きタグとReleaseを作り、添付ZIPを再取得して照合します。

### 失敗した場合

- **Pages**　実行ログを確認します。**Settings → Pages → Build and deployment → Source** には **GitHub Actions** を指定し、環境 `github-pages` のデプロイ元は `main` に限定します。問題を修正してから再実行します。
- **リリース**　まず Tags と Releases（下書き含む）を確認します。どちらもなければ再実行できます。どちらかがあれば同じ版での作成は停止します。タグの指すコミットと添付内容を確認し、途中まで作成された場合は同じ実行の `release` 成果物（保持7日）を使って不足分だけを手動で補うか、新しい版を選んでください。公開済みの版を上書きしないでください。

## ローカルで開く

リポジトリのルートで次を実行し、<http://127.0.0.1:3000/> を開きます。ギャラリー自体はビルド不要です。原本の読み込みにHTTPを使うため、HTMLファイルの直接起動は避けます。

```sh
python3 -m http.server 3000 --bind 127.0.0.1
```

## 公開用ファイルを試す

Python 3.10以上とNode.jsを使います。追加パッケージは不要です。`palettes.js` はNode.jsで読み込み、Pythonの標準ライブラリでSVGとZIPを作ります。生成先には新しいディレクトリを指定します。

```sh
python3 tests/distribution.py
python3 tools/distribute.py dist/public/okinawa-patterns
python3 tools/distribute.py dist/release --version v0.1.0
python3 -m http.server 3100 --bind 127.0.0.1 --directory dist/public
```

<http://127.0.0.1:3100/okinawa-patterns/> でPagesと同じ配下パスを確認します。別の端末で次の検査を実行できます。生成先 `dist/` はGitの対象外です。

```sh
GALLERY_URL=http://127.0.0.1:3100/okinawa-patterns/ python3 tests/check.py
```

- サイトにはギャラリー、利用条件、原本とA4構図、表示用の印、条文と出力見本を収録します。設計・調査資料はGitHubにリンクします。
- 素材ZIPには `assets/` と `assets/a4/` の原色SVGをそのまま入れ、同じ場所に `-light.svg` と `-mono.svg` を生成します。使い方、対象一覧と条件、CC0・MIT全文を同梱します。サイト印や合成見本、実装、PNGは含みません。

## 題材を追加するとき

1. `assets/` に原本を置きます。文様の幅と高さは[4の倍数](design.md#敷き詰めとpng出力issue-3)にします。背景は `assets/a4/` に縦横の原本も追加します。
2. `gallery.js` の `items` にID・題名・分類・地域・説明を追加し、同じ順で `palettes.js` に配色を登録します。背景には末尾に `{ a4: 'A4用の説明', dark: false }` を付けます。原色が濃い背景では `dark: true` とし、原色の通常説明とA4説明に文字色の推奨を含め、淡色・単色の全構図には `variantNote` で案内を指定します。
3. `LICENSE.md` の対象表と原本リンク、出典・設計記録、READMEなどの現行件数を更新します。上記の配布検査とブラウザー検査で、一覧・分類・原本・配色・説明・出力を照合します。

## ファイルと検証

- `assets/` に60題材の原本SVGとサイト用の `mark.svg`、`assets/a4/` に背景の縦横30構図を収録しています。原本60通り、その淡色・単色120通り、A4背景90通りの計270通りが選べます。
- `palettes.js` が派生色の対応表です。ファイル名の `-light` は淡色、`-mono` は単色、色の接尾辞がないものは原色です。ギャラリーから保存したA4背景には `-a4-portrait` または `-a4-landscape` が付きます。ZIPでは原本のパスに合わせて `a4/` 配下で `-portrait` または `-landscape` を使います。
- `index.html` と `gallery.css` が一覧と使用例を構成します。`gallery.js` 冒頭の一覧にID、題名、分類、地域、着想をまとめ、表示とダウンロードで共有しています。
- ブラウザー検証には Python 3.10 以上、Playwright、Pillow、Chromium が必要です。ギャラリーのローカルサーバーを起動したまま別の端末で `python3 tests/check.py` を実行します。時間を短くしたいときは `python3 tests/check.py base`、`export:1/2`、`export:2/2`、`variants:1/2`、`variants:2/2` のように分け、別々の端末で同時に実行できます。引数なしなら全項目を順に検査します。Chromium は PATH 上の `chromium` を優先し、なければ Playwright のインストール先を使います。

配布条件の日本語表示と素材一覧・条文へのリンク、SVG構造・外部依存、一覧との対応、幅320〜1360pxの7条件、一覧の列数と題名・保存ボタンの配置、原本の取得、PNGの寸法・色・透明部分、文様の継ぎ目、配色表の過不足、敷き詰めの周期・端・プレビューとの対応、入力上限と生成失敗の表示を検査します。配色切り替え、A4の比率と本文領域も確認します。敷き詰めSVGをオフラインで単独描画し、同じ設定のPNGと画素比較します。

LibreOffice Impress では、最初の12題材の単体PNG12点・敷き詰めSVGとPNG各6点・A4背景18通りのSVGとPNG、第2弾から第5弾の各12題材についてそれぞれ単体と敷き詰めのSVG・PNG計36点・A4背景18通りのSVGとPNGを挿入し、PDF出力を確認しました。Microsoft Word・PowerPoint での実機動作と紙への印刷は未検証です。
