# 稼ぎにつながる公開ツールを練習する: ImageMagick と Python（pdfplumber・openpyxl）で「手作業の仕事」を速くする

作成: 2026-11-30 / 対象: 五十嵐 雄 / 所要時間の目安: 前半 40 分 + 後半 60 分 / 前提: [03](./03-tool-install-pattern.md)・[04](./04-pandoc-handson.md)・[05](./05-vscode-handson.md) をやった（PowerShell、ハッシュ値、pandoc、VS Code + Git for Windows）、[06](./06-crowdsourcing-first-steps.md) を読んだ

06 では、クラウドソーシングで実際に募集されている仕事を見ました。
今回は、その中の「手作業の仕事」を**公開ツールで速くする**練習をします。分野はゲノム学とは関係ありません。

先に結論を書いておきます。

- 選んだ道具は 2 つです。**ImageMagick**（画像の一括加工）と、**Python + pdfplumber + openpyxl**（PDF から文字と表を取り出して Excel にする）。どちらも今の Windows 10 で今日動かせて、06 の案件 A・B・C・H・I に直接つながります。
- 道具で速くなるのは**作業の一部**です。たとえば案件 C（1 品 40 円）は、画像の加工が数秒になっても、出品の登録は手作業のままです。**単価そのものは上がりません。**
- 道具が効くのは、**「同じ作業を何十回もくり返す」**仕事と、**「PDF に文字のデータが入っている」**仕事です。スキャンした紙の PDF や手書きのアンケートには、今回の道具はそのままでは効きません。
- いちばん大きいのは時給より、**案件 H・I（Python が条件、5,000 円〜3 万円）に応募できる入口に立てる**ことだと考えます（6 章の考察）。

> この文書の版・ファイル名・ハッシュ値は、2026-11-30 に Claude が配布ページを開いて確認したものです。練習用のファイルは [`samples/07/`](./samples/07/) に置きました（画像も PDF もすべて架空です）。

---

## 1. 06 の案件のどこが、どの道具で速くなるか

| 06 の案件 | 手作業で時間がかかるところ | 道具 | 速くなるか |
| --- | --- | --- | --- |
| C: EC サイトの出品（1 品 40 円） | 商品写真を 1 枚ずつ開いて、大きさをそろえ、余白を付けて保存する | **ImageMagick** | **速くなる。** 何十枚でも 1 行のコマンドで同じ加工ができる。ただし登録作業は手作業のまま |
| E: ココナラの「画像を変換します」系の出品 | 形式の変換（PNG → JPG）、縮小、位置情報の削除 | **ImageMagick** | **速くなる。** 自分が出品する側になるなら、作業の大部分が道具で済む |
| A: PDF から Word へ文字起こし（8,000 円） | PDF の文章を見ながら打ち直す | **pdfplumber** + pandoc（04） | **PDF に文字のデータが入っていれば、大きく速くなる。** 取り出した文章を確認・整形するだけになる。スキャン画像の PDF では効かない |
| B: アンケートの Excel 入力（1 件 20 円） | PDF・画像を見ながら 1 件ずつ入力する | **pdfplumber + openpyxl** | **PDF に表のデータが入っていれば速くなる。** 画像や手書きなら効かない。依頼者が「手入力」を求めているなら、それに従う |
| H: CSV 変換・整形ツールの作成（〜5,000 円） | 指定の形式に変換する手順を作る | **Python + openpyxl** | **応募条件そのもの。** 「Excel・Python・GAS・VBA のどれか」が条件だった |
| I: 公的データの抽出・名寄せ（1〜3 万円） | 支給データから必要な項目を抜き出してそろえる | **Python**（今回の延長で pandas へ） | 今回は入口まで。表記ゆれをそろえる処理は次の段階 |

**ここでの考え方**: 道具を選ぶときは「何ができる道具か」より先に、**「どの仕事の、どの手順が、何回くり返されるか」**を見ます。1 回しかしない作業なら、道具を覚える時間のほうが長くなります。

---

## 2. 候補から 2 つに絞った理由

候補は 7 つありました。条件は「**Windows 10 + VS Code + Git for Windows の今の PC で、今日、WSL なしで動かせること**」と「**06 の案件に直接つながること**」です。

### 選んだもの

| 道具 | 選んだ理由 | 根拠 |
| --- | --- | --- |
| **ImageMagick** 7.1.2-36 | Windows 10/11 対応と公式に明記。インストーラで入る。**商用利用を許すライセンス**なので、仕事に使ってよい | 配布ページに「Compatible with Windows 10/11」[1]、ライセンスの要約に「personal, internal, or commercial purposes」で使ってよいと明記 [2] |
| **Python 3.14 + pdfplumber 0.11.11 + openpyxl 3.1.5** | 3 つとも Windows で動き、ライセンスは MIT（商用利用可）。06 の案件 H・I の応募条件（Python）に直結。**今後のバイオインフォマティクスの学習にもそのまま使える** | Python 3.14 は Windows 10 以降をサポート [3]。pdfplumber は MIT、Python 3.10〜3.14 に対応と表示 [4]。openpyxl も MIT [5] |

### 落とした候補

| 候補 | 落とした理由 | 根拠 |
| --- | --- | --- |
| FFmpeg | 06 で見つけた案件に、動画・音声の変換はありませんでした。04 の「次に試すならこれ」で紹介済みなので、動画編集の案件を見つけたときに改めて | 06 の 2 章 |
| Whisper 系の文字起こし | 動かすのに FFmpeg と PyTorch（数 GB）が必要で、速く動かすには GPU が要ります。音声の文字起こし案件は 06 では扱っていません。また、AI の出力をそのまま納品すると聞き間違いが残ります（論文でも、雑音や専門用語で誤りが増えることが評価されています） | openai-whisper の依存パッケージに `torch`・`numba` などが並ぶ [6]。Radford ら（2023）[7] |
| tabula（tabula-py） | PDF の表抽出の定番ですが、**Java の実行環境が別に必要**です。入れる物が 1 つ増えるので、Python だけで済む pdfplumber にしました | tabula-py の説明に「Java 8+」が必要と明記 [8] |
| ripgrep | 便利ですが、「検索」は 06 の案件の作業そのものではありません。04 で紹介済み | 04 の「次に試すならこれ」 |
| jq | JSON を扱う道具です。06 の案件は Excel・CSV・PDF が中心で、JSON はありませんでした | 06 の 2 章 |

> **考察**: 落とした候補も「悪い道具」ではありません。たとえば Whisper は研究室のセミナーの録音を文字にするのに役立ちます。今回は「06 で実際に見た案件」に絞ったので、この 2 つになりました。案件が変われば選ぶ道具も変わる、というのが 1 章の考え方です。

---

## 3. ハンズオン 1: ImageMagick で商品写真を一括加工する（案件 C・E）

### 全体像

```
ImageMagick の配布ページ（imagemagick.org → GitHub の Releases）
   │
   ├─(A) 版を選ぶ … Q8 / Q16 / HDRI / dll / static の読み方（新しく覚えること）
   ├─(B) ハッシュ値を確かめる（04 の復習）
   ├─(C) インストーラで入れる → PowerShell を開き直す（PATH の復習）
   ├─(D) 動作確認: magick -version
   └─(E) 練習: 写真 5 枚を「800×800・白い余白・位置情報なし」に一括でそろえる
```

### (A) 版を選ぶ

ImageMagick の配布ページ https://imagemagick.org/download/ を開き、**Windows Binary Release** の欄を見ます [1]。
同じものが GitHub の Releases（https://github.com/ImageMagick/ImageMagick/releases/tag/7.1.2-36 ）にも並んでいて、**Assets は 95 個**ありました。SeqKit や pandoc よりずっと多いので、ファイル名の読み方がいちばんの練習になります。

配布ページの説明 [1] によると、ファイル名の部品は次の意味です。

| 部品 | 意味 | 今回は |
| --- | --- | --- |
| `x64` / `arm64` / `x86` | CPU の種類。`x64` は一般的な 64 ビットの PC | **`x64`**（03 の 2 節で確認した「x64 ベース プロセッサ」） |
| `Q8` / `Q16` | 色の 1 成分を 8 ビットで持つか 16 ビットで持つか。Q16 のほうが精密で、メモリを多く使う | **`Q16`** |
| `HDRI` | 明るさの範囲が広い画像を扱える計算方式 | **付いているもの**（公式の推奨） |
| `dll`（Dynamic）/ `static` | 部品を別ファイルに分けるか、1 つにまとめるか | **`dll`**（公式の推奨） |
| `portable` … `.7z` | インストール不要の版。7z という圧縮形式 | 今回は使わない |
| `.exe` | インストーラ | **これを使う** |
| `linux` / `macos` / `.AppImage` / `.tar.xz` | Linux・Mac 用 | × |
| `.cdx.json` / `.intoto.jsonl` | 部品の一覧や、作られ方の証明書。道具そのものではない | × |

公式が「64 ビットの Windows におすすめ（Recommended for 64-Bit Windows）」としているのは、**`ImageMagick-7.1.2-36-Q16-HDRI-x64-dll.exe`**（23.5 MB）です [1]。これを選びます。

> **なぜ portable 版（.7z）ではなくインストーラなのか**: pandoc（04）では「後片付けが簡単な zip」を選びました。ImageMagick の portable 版は `.zip` ではなく `.7z` で、Claude は Windows 10 の標準機能だけでこれを展開できるかを実機で確かめられていません。そこで、公式が推奨するインストーラを使います。インストーラを使うと、**PATH への登録**も体験できます（05 の Git for Windows と同じ）。

### (B) ハッシュ値を確かめる（04 の復習）

1. 作業フォルダを作る: `C:\Users\yuu\Documents\tools-practice`
2. インストーラをダウンロードして、このフォルダに移す。
3. エクスプローラーでこのフォルダを開き、アドレス欄に `powershell` と入力して Enter（03 の 4 節）。

```powershell
Get-FileHash .\ImageMagick-7.1.2-36-Q16-HDRI-x64-dll.exe
```

Releases に載っている値は次のとおりです（Claude が 2026-11-30 に確認）[9]。

```
cf116682e4af5634781f8418bbe304e4399a3303d8bd0322e56bbb2025501cea
```

PowerShell は大文字で表示しますが、**大文字・小文字の違いは無視して**、先頭と末尾の数文字が合っていれば、まず間違いありません（全部比べるのが本当は確実です）。

### (C) インストールして、PowerShell を開き直す

1. `.exe` をダブルクリックする。「このアプリがデバイスに変更を加えることを許可しますか？」と出たら、**確認済みの発行元**の欄を見てから「はい」。
2. 使用許諾（ライセンス）に同意して進む。
3. 「追加のタスクの選択（Select Additional Tasks）」のような画面で、**アプリケーションのフォルダを PATH に追加する**チェック（`Add application directory to your system path`）が入っていることを確かめる。ほかのチェックはそのままでかまいません。
4. 最後まで進めて完了。

> 画面の文言は版によって少し違うことがあります。Claude は Windows 実機でこのインストーラを動かしていないので、項目名が違ったら、「PATH」という語が入った項目を探してください。

**ここで、開いていた PowerShell を一度閉じて、開き直します。** 03・05 で学んだとおり、PATH は PowerShell を起動したときに読み込まれるので、インストール前から開いていた窓では `magick` が見つかりません。

### (D) 動作確認

```powershell
magick -version
```

`Version: ImageMagick 7.1.2-36 Q16-HDRI x64 ...` のように表示されれば成功です。
公式の確認手順 [1] にならって、組み込みの見本画像も作ってみます。

```powershell
magick logo: logo.gif
magick identify logo.gif
```

| 部分 | 意味 |
| --- | --- |
| `magick` | ImageMagick 7 の入口の命令。すべての機能をこの後ろに書く |
| `logo:` | ImageMagick に組み込まれている見本画像（ファイルではない） |
| `identify` | 画像の情報（形式、縦横の大きさ、色数など）を表示する |

> **`convert` ではなく `magick` を使う理由**: 古い解説では `convert 入力 出力` と書かれていますが、**Windows には同じ名前の別の命令（ディスクの形式を変える `convert.exe`）が最初から入っています**（Claude の知識による説明で、Windows 実機では確かめていません）。ImageMagick 7 の公式の説明でも、まず `magick` から使い始めるよう案内されています [10]。

### (E) 練習: 写真 5 枚を一括でそろえる

練習用の写真は、あなたのリポジトリに入れました（[`samples/07/images/`](./samples/07/images/)）。研究室の備品を出品する、という**架空の**設定です。
まず GitHub Desktop で **Fetch origin → Pull origin** を押して、手元のリポジトリを最新にしてから、作業フォルダにコピーします。

```powershell
Copy-Item -Recurse ..\skills-introduction-to-github\public-repos\samples\07\images .\images
magick identify .\images\*.jpg
```

| 部分 | 意味 |
| --- | --- |
| `Copy-Item -Recurse コピー元 コピー先` | フォルダの中身ごとコピーする |
| `..\` | 1 つ上のフォルダ（`Documents`）。そこから `skills-introduction-to-github` に入る |
| `*.jpg` | 「`.jpg` で終わるファイル全部」。`*` は何文字でもよい、という意味（ワイルドカード） |

5 枚の大きさがばらばらなのが分かります（2400×1800、1800×2400、3000×2000、2000×2000、1600×1200）。

#### ① 写真に「撮った場所」が入っていないか見る

スマートフォンで撮った写真には、**撮影した場所の緯度・経度（GPS 情報）**が入っていることがあります。出品する写真に自宅の位置が入っていたら困ります。

```powershell
magick identify -format "%[EXIF:*]" .\images\01-pipette-stand.jpg | Select-String GPS
```

```
exif:GPSLatitude=35/1,40/1,52/1
exif:GPSLatitudeRef=N
exif:GPSLongitude=139/1,46/1,1/1
exif:GPSLongitudeRef=E
...
```

北緯 35 度 40 分 52 秒、東経 139 度 46 分 1 秒。練習用にわざと入れておいた**ダミーの位置（東京駅の近く）**です。

| 部分 | 意味 |
| --- | --- |
| `-format "%[EXIF:*]"` | 写真に埋め込まれた撮影情報（EXIF）をすべて表示する |
| `\|` | パイプ。左の命令の出力を、右の命令に渡す |
| `Select-String GPS` | 渡された行のうち、`GPS` を含む行だけを残す（PowerShell の命令） |

#### ② 1 行で 5 枚を加工する

```powershell
mkdir out
magick mogrify -path out -resize 800x800 -background white -gravity center -extent 800x800 -strip -quality 85 .\images\*.jpg
```

長いので、部品ごとに読みます（03 の 9 節「コマンドの構造の読み方」）。

| 部分 | 意味 |
| --- | --- |
| `mogrify` | **たくさんのファイルに同じ加工をする**命令 [10] |
| `-path out` | 結果を `out` フォルダに書き出す。**これを付けないと元のファイルが上書きされる**ので、必ず付ける |
| `-resize 800x800` | 縦横の比を保ったまま、800×800 の枠に収まるよう縮小する |
| `-background white -gravity center -extent 800x800` | 中央に置いて、足りない部分を白で埋め、ちょうど 800×800 の正方形にする（EC サイトで多い形） |
| `-strip` | **撮影情報（GPS を含む）を取り除く** [11] |
| `-quality 85` | JPEG の画質（0〜100）。85 前後で、見た目をほぼ保ったままファイルが小さくなる |
| `.\images\*.jpg` | 対象のファイル（材料） |

結果を確かめます。

```powershell
magick identify .\out\*.jpg
magick identify -format "%[EXIF:*]" .\out\01-pipette-stand.jpg | Select-String GPS
(Get-ChildItem .\images\*.jpg | Measure-Object Length -Sum).Sum
(Get-ChildItem .\out\*.jpg | Measure-Object Length -Sum).Sum
```

- 5 枚とも **800x800** になっている。
- 2 行目は**何も表示されない**（GPS が消えた）。03 の 6 節「沈黙は成功」と同じです。
- 合計の大きさは、約 54 万バイト → **約 10 万バイト**（Claude の Linux 環境の ImageMagick 6.9 での値。7.1 では少し違う数字になります）。

#### ③ 一覧画像（コンタクトシート）を作る

依頼者に「こう加工しました」と見せるとき、1 枚にまとめると伝わりやすくなります。

```powershell
magick montage .\out\*.jpg -tile 5x1 -geometry 200x200+4+4 sheet.jpg
Invoke-Item .\sheet.jpg
```

| 部分 | 意味 |
| --- | --- |
| `montage` | 複数の画像を並べて 1 枚にする |
| `-tile 5x1` | 横 5 枚 × 縦 1 段に並べる |
| `-geometry 200x200+4+4` | 1 枚を 200×200 にして、周りに 4 ピクセルの隙間を空ける |
| `Invoke-Item` | ファイルを、Windows でふだん使うアプリで開く（ダブルクリックと同じ） |

> **考察（案件 C の場合）**: 画像編集ソフトで 1 枚ずつ「開く → 大きさを変える → 余白を付ける → 保存」をすると、慣れても 1 枚 1〜2 分はかかると思います（Claude の推定）。50 品なら 1 時間前後です。`mogrify` なら数秒で終わり、しかも**全部が同じ条件でそろう**ので、やり直しも 1 行です。ただし案件 C の報酬は「1 品 40 円」で、出品の登録は手作業のままです。**時間は縮んでも、1 品あたりの報酬は変わりません。** 道具が効くのは「時給の底上げ」までで、単価の安さそのものは解決しない、と考えておくのが正直です。

#### 安全のために: 知らない人から受け取った画像の扱い

ImageMagick の配布ページには、「使う前に、自分の環境に合った**セキュリティポリシー**を設定することを強くすすめる」と書かれています [1][12]。
画像ファイルには、細工をして読み込んだ側のプログラムの不具合を突くものがあり得るためです。今回の練習は自分のファイルだけなので設定は不要ですが、**仕事で知らない人の画像を大量に扱う前には、公式のセキュリティポリシーの説明 [12] を読む**ようにしてください。

---

## 4. ハンズオン 2: Python で PDF の文章と表を取り出す（案件 A・B・H）

### 全体像

```
python.org
   │
   ├─(A) Python install manager を入れる（Python の「版の管理係」）
   ├─(B) py install 3.14 で Python 本体を入れる
   ├─(C) 作業フォルダに「仮想環境」を作る（このフォルダ専用の Python）
   ├─(D) pdfplumber と openpyxl を入れる … 名前と発行元を確かめる（05 のステップ H と同じ作法）
   └─(E) 練習: アンケートの PDF から、表を Excel に、文章を Markdown → Word に
```

### (A) Python install manager を入れる

Python は 3.14 から、Windows での入れ方が変わりました。公式ドキュメントは **Python install manager** という「版の管理係」を入れて、そこから Python 本体を入れる方法をすすめています。従来のインストーラは 3.14 で非推奨になり、**3.16 以降は作られません** [3]。

1. https://www.python.org/downloads/windows/ を開く。
2. 一番上の **「Latest Python install manager - Python install manager 26.4」** の項目（2026-10-09 公開）にある **Download Installer (MSIX)** を押す [13]。
3. ダウンロードしたファイルをダブルクリックして **「インストール」**。

公式ドキュメントによると、Microsoft Store から入れても**中身は同じ**です [3]。

> **`python` ではなく `py` と打つ理由**: Windows では、Python を入れる前から `python` と打つと Microsoft Store が開く仕組み（アプリ実行エイリアス）があります。`py` を使えば、この取り違えを避けられます。

### (B) Python 3.14 を入れる

**PowerShell を開き直してから**（PATH の復習）、次を打ちます。

```powershell
py install 3.14
py list
py -V:3.14 --version
```

| 部分 | 意味 |
| --- | --- |
| `py install 3.14` | Python 3.14 の最新版（2026-11-30 時点で 3.14.10）を入れる [3][13] |
| `py list` | 入っている Python の一覧を表示する |
| `py -V:3.14` | 「3.14 を使って」という指定。**`-V:` はほかの指定より前に書く**決まりがある [3] |

初めて入れるとき、**PATH にフォルダを追加するか**を聞かれることがあります。公式ドキュメントでは「`py` を使うなら追加は任意」とされています [3]。今回は `py` を使うので、どちらを選んでもかまいません。

> **なぜ最新の 3.15 ではなく 3.14 なのか**: 2026-11-30 時点で 3.15 も出ています [13]。ただ、今回使う pdfplumber の対応表示は **3.10〜3.14** まででした [4]。道具の側が対応を表示している版を選ぶほうが、つまずきにくいです。これも「版を選ぶ」の一部です。

### (C) 作業フォルダと仮想環境を作る

```powershell
cd C:\Users\yuu\Documents\tools-practice
mkdir pdf
cd pdf
Copy-Item ..\..\skills-introduction-to-github\public-repos\samples\07\07-survey.pdf .
Copy-Item ..\..\skills-introduction-to-github\public-repos\samples\07\pdf_to_excel.py .
py -V:3.14 -m venv .venv
```

| 部分 | 意味 |
| --- | --- |
| `-m venv .venv` | **仮想環境**を `.venv` というフォルダに作る。仮想環境とは「このフォルダ専用の Python の部屋」で、ここに入れた部品はほかの作業に影響しない |

公式ドキュメントも、作業（プロジェクト）ごとに仮想環境を作ることをすすめています [3]。
**仕事ごとに部屋を分けておけば、ある依頼のために入れた部品が、別の依頼の作業を壊すことがありません。** 03 の 3 節「作業フォルダを分ける理由」と同じ考え方です。

> 公式は `.venv\Scripts\Activate` で仮想環境を「有効にする」方法を紹介していますが [3]、Windows の PowerShell は初期設定でスクリプトの実行を止めることがあり、初心者がよくつまずきます。この教材では有効にせず、**`.\.venv\Scripts\python.exe` と、部屋の中の Python を直接指定する**書き方にします。打つ文字は長くなりますが、確実です。

### (D) 部品を入れる: 名前と発行元を確かめる

Python の部品（パッケージ）は **PyPI**（https://pypi.org ）という公開の倉庫から入れます。
GitHub の Releases や VS Code の拡張機能と同じく、**似た名前の偽物**が置かれることがあります。オープンソースの部品の倉庫を狙った攻撃をまとめた研究でも、有名なパッケージに似せた名前で登録する手口（タイポスクワッティング）が主な手口の 1 つとして挙げられています [14]。

入れる前に、PyPI のページで次を確かめます（05 のステップ H「安全に選ぶためのポイント」の表と同じ観点です）。

| 確かめること | pdfplumber | openpyxl |
| --- | --- | --- |
| 正確な名前 | `pdfplumber` | `openpyxl` |
| PyPI のページ | https://pypi.org/project/pdfplumber/ | https://pypi.org/project/openpyxl/ |
| ソースコード | https://github.com/jsvine/pdfplumber （作者 Jeremy Singer-Vine さん） | https://foss.heptapod.net/openpyxl/openpyxl |
| 版（2026-11-30 時点） | 0.11.11（2026-11-21 公開） | 3.1.5 |
| ライセンス | MIT [4] | MIT [5] |

確かめたら、**版を指定して**入れます。

```powershell
.\.venv\Scripts\python.exe -m pip install pdfplumber==0.11.11 openpyxl==3.1.5
.\.venv\Scripts\python.exe -m pip list
```

| 部分 | 意味 |
| --- | --- |
| `.\.venv\Scripts\python.exe` | 部屋の中の Python（道具） |
| `-m pip install` | pip（Python の部品を入れる係）で部品を入れる |
| `==0.11.11` | 版を固定する。**同じ版を使えば、あとで同じ結果を再現できる**（研究と同じ考え方） |

`pip list` に `pdfplumber`、`openpyxl` に加えて、`pdfminer.six`、`pypdfium2`、`pillow` なども並びます。pdfplumber が中で使う部品が、自動で一緒に入ったものです [4]。

### (E) 練習: アンケートの PDF を Excel と Word にする

練習用の PDF（[`samples/07/07-survey.pdf`](./samples/07/07-survey.pdf)）は 2 ページです。1 ページ目が依頼の文章、2 ページ目が**架空の**研究室見学会アンケート 12 件の表です。06 の案件 B（アンケートの Excel 入力）を小さくしたものだと思ってください。

まず `Invoke-Item .\07-survey.pdf` で中身を見てから、スクリプトを動かします。

```powershell
.\.venv\Scripts\python.exe pdf_to_excel.py 07-survey.pdf
```

```
表 12 行を 07-survey.xlsx に、文章を 07-survey.md に書き出しました
```

```powershell
Invoke-Item .\07-survey.xlsx
```

Excel で、回答番号・学年・満足度・参加した企画・自由記述の 5 列 × 12 行が入っていること、G2 のセルに満足度の平均 **4** が出ていることを確かめてください。

#### スクリプトを読む

`pdf_to_excel.py` を VS Code で開いて（05）、上から読んでみてください。やっていることは 4 つだけです。

| 行 | やっていること |
| --- | --- |
| `pdfplumber.open(pdf_path)` | PDF を開く |
| `page.extract_tables()` | ページの中の表を取り出す。pdfplumber は、PDF に描かれた**縦線・横線を手がかりにセルの区切りを見つけます** [4]（この方法は Nurminen の修士論文 [15] を参考にしていると README に書かれています） |
| `page.extract_text()` | 表がないページは、文章として取り出す |
| `ws.append(row)` / `wb.save(...)` | openpyxl で、1 行ずつ Excel に書き、保存する |

途中で、**「数字の列を文字から数値に直す」**処理をしています。PDF から取り出した `5` は文字の「5」なので、そのままだと Excel の平均の計算に使えません。こういう**「見た目は同じでも中身が違う」問題**を直すのが、整形の仕事（案件 H・I）の中心です。

#### 自分で 1 つ足してみる（練習問題）

Excel で、学年ごとの平均を出してみてください。依頼文（1 ページ目）に「学年ごとの満足度の平均を出してください」と書いてあります。

```
=AVERAGEIF(B2:B13,"1年",C2:C13)
```

答え: 1 年 **4.2**、2 年 **4.0**、3 年 **約 3.67**。合っていれば、表は正しく取り出せています。

#### 文章を Word にする（04 の pandoc とつなげる）

```powershell
Get-Content .\07-survey.md -Encoding UTF8
..\..\pandoc-practice\pandoc.exe 07-survey.md -o 07-survey.docx
Invoke-Item .\07-survey.docx
```

`Get-Content` の表示を見ると、**文の途中で改行されている**ところがあります（例: 「参加者 12」で改行して、次の行が「名にアンケートを…」）。
PDF には「文」という単位がなく、**ページ上のどこに何の文字があるか**しか記録されていないため、行の折り返しがそのまま改行として出てきます。
これを直すのは人の仕事です。04 で使った `east_asian_line_breaks` の考え方もここで役に立ちます。

> **考察（案件 A の場合）**: 案件 A は「約 30 ページを Word に打ち直す（8,000 円）」でした。PDF に文字のデータが入っていれば、打ち込みはほぼなくなり、**残るのは改行の修正・見出しの整え・図の配置・読み合わせ**です。06 では 4〜6 時間と見積もりましたが、その半分程度になる可能性があります（Claude の推定で、実測ではありません）。
> ただし、案件 A の依頼文には「PDF・紙の説明書」とありました。**紙をスキャンした PDF は「文字の画像」なので、pdfplumber では文字が取れません**（pdfplumber 自身も「スキャンした PDF より、機械で作られた PDF に向いている」と書いています [4]）。応募の前に、**PDF の文字をマウスで選択できるか**を確かめるのが先です。選択できなければ、手で打つ見積もりのままにしておきます。

---

## 5. つまずいたとき

| 症状 | 原因と対処 |
| --- | --- |
| `magick : 用語 'magick' は ... 認識されません` | インストール前から PowerShell を開いたままです。**閉じて開き直す**。それでもだめなら、インストーラをもう一度実行して PATH のチェックを確かめる |
| `convert` と打ったら「無効なパラメーター」のような表示が出た | Windows の別の `convert.exe` が動いています。**`magick` を使う** |
| `mogrify` で元の写真が変わってしまった | `-path out` を付け忘れています。`images` フォルダをリポジトリからコピーし直す（元はリポジトリにあるので安心） |
| `py : 用語 'py' は ... 認識されません` | install manager を入れたあと PowerShell を開き直していません。それでもだめなら、公式の「トラブルシューティング」の節を見る [3] |
| `python` と打ったら Microsoft Store が開いた | アプリ実行エイリアスです。この教材では **`py`** と **`.\.venv\Scripts\python.exe`** を使う |
| `No module named 'pdfplumber'` | 部屋の外の Python で動かしています。**`.\.venv\Scripts\python.exe`** から始まっているか確かめる |
| `pip install` が `Could not find a version` | 名前のつづりか版の番号が違います。PyPI のページで正確な名前を確かめる |
| Excel に 0 行しか入らない | その PDF の表に**罫線がない**か、スキャン画像です。罫線のない表は `table_settings` を変えると取れることがあります [4]（次の段階の練習） |
| `.docx` の文が途中で切れている | 4 章の「文章を Word にする」のとおり、PDF の改行がそのまま出ています。人が直す部分です |

---

## 6. 仕事で使うときの注意と、正直な見通し

### (1) 依頼者のデータを外に出さない

今回の 2 つは、**どちらもあなたの PC の中だけで動きます。** ネット上の「無料 PDF 変換サイト」のように、依頼者のファイルを他人のサーバーに送る必要がありません。
これは、依頼者に安心してもらえる**説明できる強み**になります（「ファイルは自分の PC から外に出さずに処理します」）。ただし、そう書くなら本当に守ること、そして 06 の 5 章のとおり**研究室のデータや大学の PC を仕事に使わない**ことは変わりません。

### (2) 道具を使ったことで、確認を省かない

道具は「全部に同じ処理をする」のが得意な分、**間違いも全部に同じように入ります。** 納品の前に、少なくとも次を確かめます。

- 件数が合っているか（今回なら 12 件）。
- 合計や平均が、元の資料と合っているか（今回なら学年別の平均）。
- 1 件か 2 件は、元の PDF と 1 文字ずつ見比べる。

依頼文に「手で入力してください」「照合してください」とある場合は、その指示に従います。道具を使ったかどうかより、**正しく納品できたか**が評価されます。

### (3) 見通し（Claude の推定）

| 段階 | できること | 稼ぎの見込み |
| --- | --- | --- |
| この教材を終えたところ | 案件 C・E の画像加工、文字データ入りの PDF の書き起こし（案件 A）・表の入力（案件 B）が速くなる | **単価は変わらない。** 同じ時間でこなせる件数が増え、時給が少し上がる程度。06 の「最初の評価 1 件」を取る助けにはなる |
| Python で pandas まで進んだら（1〜2 ヶ月） | 案件 H（CSV 整形ツール、〜5,000 円）・案件 I（名寄せ、1〜3 万円）に**応募できる** | 応募できることと、選ばれることは別。案件 I は 87 人が応募していた（06）。**GitHub に見本を置く**のが差になる |

> **考察**: 06 の 7 章で「入力作業は、続けても単価が上がりにくく、今後は AI による自動化とも競合する」と書きました。言語モデルが仕事に与える影響を推定した研究でも、影響を受けうる作業は特定の職種に限らず広い範囲に及ぶとされています [16]。
> だとすると、稼ぐ側が持つべきなのは「速く打てること」より、**「どの作業を道具に任せ、どこを人が確かめるかを決められること」**だと考えます。今回の練習で、PDF の改行を直したり、平均で結果を確かめたりした部分がそれに当たります。
> もう 1 つ、今回の Python の部分は**そのまま研究に使えます**。pdfplumber で論文の補足資料（PDF の表）を Excel にする、openpyxl で実験結果の表を整える、という使い方です。稼ぐための練習と研究のための練習を分けずに済むのが、Python を選んだいちばんの理由です。

---

## 7. 次の一歩

1. この教材の手順を自分の PC で試し、つまずいたところを Claude に聞く。
2. 練習で作った `sheet.jpg`（一覧画像）と、PDF → Excel のスクリプトを、**見本として GitHub に置く**（研究室のデータは使わない）。06 の 4 章のプロフィールの「見本」の欄に書けるものになります。
3. 次の教材の候補: **Python + Jupyter（VS Code 上）と pandas** で、CSV の整形と名寄せ（案件 H・I の型）。

---

## 参考文献

1. ImageMagick. Download（Windows Binary Release。Compatible with Windows 10/11、Recommended for 64-Bit Windows: `ImageMagick-7.1.2-36-Q16-HDRI-x64-dll.exe`、x64/arm64/x86・Q8/Q16・HDRI・Dynamic/Static の説明、`magick logo: logo.gif` による確認、セキュリティポリシーの推奨、portable 版は .7z）. https://imagemagick.org/download/ （2026-11-30 閲覧）
2. ImageMagick. License（個人・社内・商用の目的で自由に使える、再配布時は表記とライセンスの同梱が必要）. https://imagemagick.org/license/
3. Python Software Foundation. Using Python on Windows — Python 3.14.10 documentation（Python install manager、`py install`、`py list`、`-V:TAG`、仮想環境の推奨、PATH は `py` を使うなら任意、Python 3.14 は Windows 10 以降をサポート、従来のインストーラは 3.14 で非推奨・3.16 以降は作られない）. https://docs.python.org/3.14/using/windows.html
4. Singer-Vine J, et al. pdfplumber 0.11.11（README: 「スキャンした PDF より機械で作られた PDF に向く」、`extract_tables` は罫線を手がかりにする、依存: pdfminer.six・Pillow・pypdfium2、MIT License、Python 3.10〜3.14）. https://pypi.org/project/pdfplumber/ ／ https://github.com/jsvine/pdfplumber
5. openpyxl 3.1.5（MIT License、Python 3.8 以降）. https://pypi.org/project/openpyxl/
6. openai-whisper 20250625（依存パッケージ: torch、numba、numpy、tiktoken ほか）. https://pypi.org/project/openai-whisper/
7. Radford A, Kim JW, Xu T, Brockman G, McLeavey C, Sutskever I. Robust Speech Recognition via Large-Scale Weak Supervision. *Proceedings of the 40th International Conference on Machine Learning (ICML)*, PMLR 202. 2023. https://arxiv.org/abs/2212.04356
8. tabula-py 2.11.0（Requirements: Java 8+）. https://pypi.org/project/tabula-py/
9. ImageMagick/ImageMagick. Release 7.1.2-36（2026-11-16 公開、Assets 95 個、`ImageMagick-7.1.2-36-Q16-HDRI-x64-dll.exe` 23.5 MB、sha256:cf116682…1cea）. https://github.com/ImageMagick/ImageMagick/releases/tag/7.1.2-36
10. ImageMagick. Command-line Tools（初めての人は `magick` から始める。`magick identify` などの道具の一覧）. https://imagemagick.org/command-line-tools/
11. ImageMagick. Command-line Options（`-strip`: 画像からプロファイルやコメントを取り除く、`-extent`、`-gravity`、`-path`、`-quality`）. https://imagemagick.org/command-line-options/
12. ImageMagick. Security Policy. https://imagemagick.org/security-policy/
13. Python Software Foundation. Python Releases for Windows（Python install manager 26.4: 2026-10-09、Python 3.14.10・3.15.2: 2026-10-25）. https://www.python.org/downloads/windows/ （2026-11-30 閲覧）
14. Ohm M, Plate H, Sykosch A, Meier M. Backstabber's Knife Collection: A Review of Open Source Software Supply Chain Attacks. In: *Detection of Intrusions and Malware, and Vulnerability Assessment (DIMVA 2020)*. LNCS 12223. Springer; 2020:23–43. https://doi.org/10.1007/978-3-030-52683-2_2
15. Nurminen A. Algorithmic Extraction of Data in Tables in PDF Documents. Master's thesis, Tampere University of Technology; 2013. https://trepo.tuni.fi/handle/123456789/21520
16. Eloundou T, Manning S, Mishkin P, Rock D. GPTs are GPTs: Labor market impact potential of LLMs. *Science*. 2024;384(6702):1306–1308. https://doi.org/10.1126/science.adj0998

### 確認についての注記
- **Claude が確認したこと**: ImageMagick の配布ページ・ライセンス・Releases の Assets 一覧（ファイル名・大きさ・ハッシュ値）、python.org の Windows 用ダウンロードページ、Python 3.14 の Windows 用ドキュメント、PyPI の pdfplumber・openpyxl・tabula-py・openai-whisper のページ（2026-11-30 に閲覧）。論文 [14][16] は DOI の書誌情報を確認しました。
- **Claude が実際に動かしたこと**: Linux 上の ImageMagick 6.9.12 で、3 章 (E) と同じ加工（`mogrify -resize -extent -strip`、`montage`、EXIF の GPS の確認）を `samples/07/images/` に対して行い、5 枚が 800×800 になり GPS 情報が消えることを確かめました。Python 3.13 + pdfplumber + openpyxl で `pdf_to_excel.py` を `07-survey.pdf` に対して動かし、12 行・平均 4.0・学年別の平均（4.2 / 4.0 / 3.67）、文の途中の改行を確かめました。
- **確認できなかったこと**: Windows 実機での ImageMagick のインストーラの画面（PATH のチェックの文言）と `magick` 7.1 の出力、Python install manager の初回の質問の文言、Windows 版 Python 3.14 での `pdf_to_excel.py` の動作は確かめていません。ImageMagick の portable 版（.7z）を Windows 10 の標準機能で展開できるかも確かめていません。作業時間の短縮（3 章・4 章の考察）は Claude の推定です。
- 練習用の画像・PDF は Claude が作った架空のもので、GPS 情報はダミーです。
