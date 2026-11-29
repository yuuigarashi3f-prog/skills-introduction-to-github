# 分野外のツールを試す: pandoc で Markdown を Word に変換する

作成: 2026-11-29 / 対象: 五十嵐 雄 / 所要時間の目安: 30〜45 分 / 前提: [02](./02-seqkit-handson.md) と [03](./03-tool-install-pattern.md) を一度やったことがある

02 では、ゲノム解析の道具（SeqKit）を GitHub の Releases から入手して動かしました。
今回は**ゲノム解析とはまったく関係のない道具**を同じやり方で動かして、
「GitHub で公開されている道具の使い方は、分野が違ってもほとんど同じ」ということを体験します。

題材は **pandoc（パンドック）** です。Markdown で書いた文章を、Word（`.docx`）や HTML（Web ページ）に変換してくれる道具です [1]。
研究室の進捗報告（GM）やレポートを Markdown で書いておき、提出するときだけ Word に変換する、という使い方ができます。

---

## なぜ pandoc を選んだか

| 観点 | pandoc |
| --- | --- |
| 何をする道具か | 文書の形式を変換する。README では「universal markup converter（万能の文書変換器）」と名乗っています [1] |
| 研究生活での使いどころ | GM の資料・レポートを Markdown で書いて Word に変換する。逆に、もらった Word を Markdown に戻して GitHub で管理する |
| Windows で動くか | Releases に Windows 用の `.zip` があり、展開するだけで使えます（インストーラ不要）[2] |
| 03 の復習になるか | なります。「版を選ぶ → 置く → 展開する → 動作確認」の型がそのまま使えます。ただし**ファイル名の付け方と圧縮形式が SeqKit と違う**ので、そこが新しい練習になります |

リポジトリ: https://github.com/jgm/pandoc （作者は哲学者の John MacFarlane さん。哲学の研究者が作った道具が、世界中の理系研究者に使われているのも面白いところです）

---

## この手順でやること（全体像）

```
GitHub 上の jgm/pandoc
   │
   └─(A) Releases から pandoc-3.14-windows-x86_64.zip をダウンロード
                 │
                 ├─(B) ハッシュ値でファイルが壊れていないか確かめる（新しく覚えること）
                 │
                 ├─(C) tar で展開して、pandoc.exe を動かす
                 │
                 └─(D) 進捗報告のサンプル（Markdown）を Word と HTML に変換する
```

今回はクローンはしません。練習用の文章は、**あなた自身のリポジトリ**（`skills-introduction-to-github`）に入れておきました（`public-repos/samples/04-progress-report.md`）。

---

## ステップ A: Releases から版を選んでダウンロードする

1. ブラウザで https://github.com/jgm/pandoc/releases を開く。
2. 最新版（2026-11-29 時点では **3.14**、2026-11-12 公開）の **Assets** を開く。ファイルが 14 個並んでいます。

### ファイル名を読む（ここが一番大事）

03 で「`windows` と `amd64` を含むファイルを選ぶ」と覚えましたが、**pandoc では `amd64` という語が Windows 用のファイルに出てきません**。
Claude が 3.14 の Assets を確認したところ、次のように並んでいました [2]。

| ファイル名 | 対象 | 選ぶ？ |
| --- | --- | --- |
| `pandoc-3.14-windows-x86_64.zip` | **Windows・x64 の PC。展開するだけで使える版** | **これを選ぶ** |
| `pandoc-3.14-windows-x86_64.msi` | Windows・x64 の PC。**インストーラ**（PC に組み込む版） | 今回は選ばない |
| `pandoc-3.14-x86_64-macOS.zip` / `.pkg` | Intel CPU の Mac | × |
| `pandoc-3.14-arm64-macOS.zip` / `.pkg` | M1 以降の Mac | × |
| `pandoc-3.14-linux-amd64.tar.gz` | Linux・x64（WSL や研究室のサーバー） | × |
| `pandoc-3.14-linux-arm64.tar.gz` | Linux・ARM | × |
| `pandoc-3.14-1-amd64.deb` / `-arm64.deb` | Ubuntu などの Linux 用パッケージ | × |
| `pandoc-3.14-wasm.zip` | ブラウザの中で動かす特殊な版 | × |

ここから読み取れることが 3 つあります。

1. **`x86_64` と `amd64` は同じものの別名です。** どちらも「一般的な PC の 64 ビット CPU（x64）」を指します。pandoc は Windows と Mac の版で `x86_64`、Linux の版で `amd64` と、**同じリリースの中でも呼び方が混ざっています**。
2. **`darwin` ではなく `macOS` と書かれています。** SeqKit では macOS 用が `darwin` でしたが、pandoc ははっきり `macOS` と書いています。名前の付け方は作者ごとに違います。
3. **Windows 用には ARM（`arm64`）版がありません。** pandoc の配布用の設定ファイル（`.github/workflows/release-candidate.yml`）を読むと、Windows 用は `windows-x86_64` の 1 種類だけを作る設定になっています [3]。

> 実際にあった取り違えをふまえて: 03 で確認した「システムの種類」が `x64 ベース プロセッサ` なら、**`windows` と `x86_64` を含む `.zip`** が正解です。
> 迷ったら「**OS の名前（windows）が入っているか**」を最初に見て、次に「**CPU の名前（x86_64 / amd64 / x64 のどれか）**」を見る、という順番で絞り込むと間違えにくくなります。

### `.zip` と `.msi` の違い

| | `.zip`（今回使う） | `.msi`（インストーラ） |
| --- | --- | --- |
| やること | 展開するだけ | ウィザードに沿ってインストールする |
| PC への影響 | 作業フォルダの中で完結。**フォルダを消せば元どおり** | PC 全体に組み込まれ、どのフォルダからでも `pandoc` と打てるようになる（環境変数 `Path` に登録される）[4] |
| 向いている人 | まず試してみたい人 | 毎日使うと決めた人 |

pandoc の公式インストール手順にも「msi インストーラを使いたくなければ、バイナリと説明書が入った zip ファイルもある。展開して好きな場所に置けばよい」と書かれています [4]。
今回は**試すことが目的**なので、後片付けが簡単な `.zip` を使います。

3. **`pandoc-3.14-windows-x86_64.zip`**（41.6 MB）をクリックしてダウンロードする。
4. 作業フォルダを作る。例: `C:\Users\yuu\Documents\pandoc-practice`
5. ダウンロードした `.zip` を `pandoc-practice` に移す。

---

## ステップ B: ハッシュ値で「本物で、壊れていない」ことを確かめる（新しく覚えること）

Releases の各ファイルの右側に、`sha256:0144b96e...` のような長い英数字が表示されています。これが**ハッシュ値**です。

- **ハッシュ値**: ファイルの中身から計算される「指紋」のような文字列。中身が 1 文字でも違うと、まったく違う値になります。
- だから、**ダウンロードしたファイルから自分で計算した値**と、**作者が Releases に載せている値**が一致すれば、「途中で壊れていない」「すり替えられていない」と確かめられます。
- SHA-256 は、その計算方法の名前です。

### PowerShell を作業フォルダで開く
03 の 4 節と同じです。エクスプローラーで `pandoc-practice` を開き、アドレス欄を**クリック → Ctrl + A で全選択 → `powershell` と入力 → Enter**。
最初の行が `PS C:\Users\yuu\Documents\pandoc-practice>` で終わっていれば OK です。

### ハッシュ値を計算する

```powershell
Get-FileHash .\pandoc-3.14-windows-x86_64.zip
```

| 部分 | 意味 |
| --- | --- |
| `Get-FileHash` | PowerShell に最初から入っている命令で、ファイルのハッシュ値を計算する。何も指定しなければ SHA-256 で計算する [5] |
| `.\pandoc-3.14-windows-x86_64.zip` | 計算する対象のファイル |

次のように表示されます（`Path` の列は環境によって違います）。

```
Algorithm       Hash                                                                   Path
---------       ----                                                                   ----
SHA256          0144B96E8C7B023FD382EC5EF5BDC475E873F1019D6FA72502492DF2C9A94A3B       C:\Users\yuu\...
```

Releases に載っている値は小文字、PowerShell の表示は大文字ですが、**大文字・小文字の違いは関係ありません**（同じ値です）。

### 目で比べずに、PowerShell に比べてもらう

64 文字を目で比べるのは大変なので、PowerShell に判定させます。

```powershell
(Get-FileHash .\pandoc-3.14-windows-x86_64.zip).Hash -eq "0144b96e8c7b023fd382ec5ef5bdc475e873f1019d6fa72502492df2c9a94a3b"
```

| 部分 | 意味 |
| --- | --- |
| `( ... ).Hash` | かっこの中の結果のうち、`Hash` の欄だけを取り出す |
| `-eq` | equal（等しい）。左と右が同じかを判定する。文字列の比較では大文字・小文字を区別しない [6] |
| `"0144b9..."` | Releases に載っている値（3.14 の Windows 用 zip の値。Claude がダウンロードして計算した値とも一致しました） |

`True` と表示されれば一致、`False` なら不一致です。`False` のときはダウンロードをやり直してください。

> なぜ SeqKit のときはやらなかったのか: SeqKit の Releases にもハッシュ値は表示されますが、02 では手順を短くするために省きました。
> 本来は**どの道具でも確かめるのが望ましい**習慣です。特に研究室の PC やサーバーに入れるときは、やっておくと安心です。

---

## ステップ C: 展開して、pandoc.exe を動かす

### ① 中身を先に見る（03 の 5 節の復習）

```powershell
tar -tf pandoc-3.14-windows-x86_64.zip
```

- `t` = list（一覧を表示するだけ）、`f` = 次に書くファイルを対象にする。
- **`z` は付けません。** `z` は gzip（`.gz`）用の文字で、今回のファイルは `.zip` です。Windows の `tar`（中身は bsdtar）は zip も読めて、形式は自動で判別してくれます [7]。

Claude が同じファイルで確認した結果は次のとおりです。

```
pandoc-3.14/
pandoc-3.14/COPYING.rtf
pandoc-3.14/COPYRIGHT.txt
pandoc-3.14/MANUAL.html
pandoc-3.14/pandoc.exe
```

SeqKit のときは `seqkit.exe` が 1 個だけでしたが、今回は **`pandoc-3.14` というフォルダの中に** 4 つのファイルが入っています。

| ファイル | 中身 |
| --- | --- |
| `pandoc.exe` | 道具本体（約 240 MB。SeqKit よりずっと大きい） |
| `MANUAL.html` | 説明書。ブラウザで開ける。**ネットがなくても読める**のが便利 |
| `COPYRIGHT.txt` / `COPYING.rtf` | 著作権とライセンス（使ってよい条件）の説明 |

### ② 取り出す

```powershell
tar -xf pandoc-3.14-windows-x86_64.zip
```

何も表示されずに `PS ...>` に戻れば成功です（03 の 6 節「沈黙は成功」）。

```powershell
dir
```

で、`pandoc-3.14` というフォルダができていることを確かめます。

> エクスプローラーで右クリック →「すべて展開」でも取り出せます（`.zip` は Windows 10 でも標準で扱えます）。
> ただしその場合、`pandoc-3.14-windows-x86_64\pandoc-3.14\pandoc.exe` のように**フォルダが 2 重**になります。展開先の名前を確認してください。この手順書では `tar` を使う前提で書いています。

### ③ 動作確認（フォルダの中のプログラムを動かす）

```powershell
.\pandoc-3.14\pandoc.exe --version
```

- `.\pandoc-3.14\pandoc.exe` は「**今いるフォルダの中の、`pandoc-3.14` フォルダの中の、`pandoc.exe`**」という意味です。`\` はフォルダの区切りでした（03 の 9 節）。
- `--version` は「バージョンを表示して」というオプションです。SeqKit では `version`（ハイフンなし）でしたが、pandoc では `--version`（ハイフン 2 つ）です。**書き方は道具ごとに違う**ので、`--help` か README で確かめる習慣をつけましょう。

1 行目に `pandoc 3.14` と表示されれば成功です。

### ④ 毎回打つのが長いので、pandoc.exe を作業フォルダに移す

```powershell
Move-Item .\pandoc-3.14\pandoc.exe .
```

| 部分 | 意味 |
| --- | --- |
| `Move-Item` | ファイルを移動する PowerShell の命令 |
| `.\pandoc-3.14\pandoc.exe` | 移動するもの |
| `.` | 移動先。**今いるフォルダ**（03 の 9 節） |

これで以後は `.\pandoc.exe` と打つだけで動きます。確認:

```powershell
.\pandoc.exe --version
```

---

## ステップ D: 進捗報告のサンプルを変換する

### ① 練習用の Markdown をコピーする

このプルリクエストをマージすると、あなたのリポジトリに `public-repos/samples/04-progress-report.md` が入ります。

1. GitHub Desktop で `skills-introduction-to-github` を開き、**Fetch origin** → **Pull origin** を押して、最新の状態を手元に取り込む。
2. **Repository → Show in Explorer** でフォルダを開き、`public-repos\samples\04-progress-report.md` を `pandoc-practice` にコピーする。
3. コピーしたファイルの名前を `progress-report.md` に変える。

PowerShell でやる場合は、次の 1 行でコピーと名前の変更を同時にできます（クローンした場所が違う場合は、手順 2 で開いたフォルダの場所に置き換えてください）。

```powershell
Copy-Item C:\Users\yuu\Documents\GitHub\skills-introduction-to-github\public-repos\samples\04-progress-report.md .\progress-report.md
```

`Copy-Item コピー元 コピー先` の形です。

> GitHub Desktop が使えないときは、ブラウザでリポジトリの `public-repos/samples/04-progress-report.md` を開き、「Download raw file」（↓のアイコン）で保存しても続けられます。

中身は、大腸菌の増殖曲線を測ったという設定の**架空の**進捗報告です（数値は練習用で、実際の測定値ではありません）。メモ帳などで開いて中身を見ておいてください。
先頭の `---` で囲まれた部分は「メタデータ」で、タイトル・著者・日付を書く場所です [8]。

### ② Word に変換する

```powershell
.\pandoc.exe progress-report.md -o progress-report.docx
```

| 部分 | 意味 |
| --- | --- |
| `.\pandoc.exe` | 道具 |
| `progress-report.md` | 材料（入力ファイル） |
| `-o progress-report.docx` | output（出力先）。**拡張子が `.docx` なので、pandoc が自動で「Word に変換するんだな」と判断します** [8] |

何も表示されなければ成功です。できたファイルを開きます。

```powershell
start progress-report.docx
```

（`start` は、ファイルをダブルクリックしたのと同じように、対応するアプリで開く命令です）

見出し・番号付きリスト・表・太字・脚注・下付き文字（OD₆₀₀ の 600）が、Word の書式になっているはずです。

### ③ 日本語の改行のところに空白が入る問題を直す

Word で「方法」の上の段落をよく見ると、`取り、` と `対数増殖期` の間に**半角の空白**が入っています。

原因: Markdown では、段落の途中の改行は「空白 1 つ」として扱うのが決まりです。英語なら単語の区切りになるので自然ですが、日本語では余計な空白になってしまいます。
pandoc には、**日本語や中国語などの文字どうしの間の改行は無視する**という設定（拡張機能 `east_asian_line_breaks`）が用意されています [8]。

```powershell
.\pandoc.exe -f markdown+east_asian_line_breaks progress-report.md -o progress-report.docx
```

| 部分 | 意味 |
| --- | --- |
| `-f` | from（入力の形式）を自分で指定する |
| `markdown+east_asian_line_breaks` | 「Markdown として読む。**ただし** `east_asian_line_breaks` の機能を足す（`+`）」 |

もう一度 `start progress-report.docx` で開くと、空白が消えています。

> Claude の確認: この空白の有無は、クラウド環境の pandoc（3.1.3。今回の 3.14 より古い版）で実際に変換し、Word ファイルの中身を見て確かめました。
> 3.14 の変更履歴にこの動作の変更は見当たりませんでしたが、もし 3.14 では最初から空白が入らなかった場合は、それも教えてください。

> Word が開いたままだと、上書き保存できずにエラーになります。**Word を閉じてから**コマンドを実行してください。

### ④ Web ページ（HTML）に変換する

```powershell
.\pandoc.exe -s -f markdown+east_asian_line_breaks progress-report.md -o progress-report.html
start progress-report.html
```

- `-s` は standalone（単独で完結した文書）の意味です。HTML では、`-s` がないと「ページの一部分」だけが作られ、ブラウザによっては**日本語が文字化け**します。`-s` を付けると、文字コードの宣言などを含む完全な Web ページになります [8]。
- Word（`.docx`）のときは `-s` が自動で付くので、②③では不要でした [8]。

### ⑤ 自分の研究室の書式に合わせる（参照用 Word ファイル）

pandoc が作る Word は、フォントや余白が pandoc の標準のものです。研究室や授業で書式が決まっているときは、**書式のお手本になる Word ファイル（参照用 docx）**を渡せます [8]。

まず、pandoc の標準のお手本を取り出します。

```powershell
.\pandoc.exe -o custom-reference.docx --print-default-data-file reference.docx
```

（「pandoc が内部に持っている `reference.docx` というファイルを、`custom-reference.docx` という名前で書き出して」という意味です）

1. `custom-reference.docx` を Word で開く。
2. **ホーム → スタイル** で「**標準**」を右クリック →「変更」から、フォント（例: 游明朝）や文字の大きさを変える。本文の段落は「標準」をもとにしているので、ここを変えると本文全体に効きます。
   見出しは「見出し 1」などのスタイルが別にあるので、変えたいときはそれぞれ変更します。
3. 上書き保存して閉じる。

お手本を使って変換します。

```powershell
.\pandoc.exe -f markdown+east_asian_line_breaks --reference-doc=custom-reference.docx progress-report.md -o progress-report.docx
```

`custom-reference.docx` の**中身の文章は使われず、書式（スタイル、余白、用紙サイズ、ヘッダー・フッター）だけ**が使われます [8]。
一度作っておけば、毎回同じ書式の Word を作れます。

### ⑥ 逆向き: Word を Markdown に戻す

pandoc は逆向きの変換もできます。

```powershell
.\pandoc.exe progress-report.docx -t gfm --wrap=none -o roundtrip.md
```

| 部分 | 意味 |
| --- | --- |
| `progress-report.docx` | 入力（拡張子から Word だと判断される） |
| `-t gfm` | to（出力の形式）。`gfm` は GitHub Flavored Markdown、つまり **GitHub で表示するのに向いた Markdown** |
| `--wrap=none` | 長い行を途中で折り返さない。指定しないと 72 文字ごとに改行が入ります [8] |

`roundtrip.md` をメモ帳で開くと、もとの Markdown に近い形に戻っています。
（表の右寄せや、先頭のメタデータなど、一部は戻りません。変換は「完全に元どおり」ではないことも覚えておきましょう）

---

## つまずいたとき

| 症状 | 原因と対処 |
| --- | --- |
| `pandoc.exe : 用語 'pandoc.exe' は ... 認識されません` | `.\` の付け忘れ。または ④ の `Move-Item` をまだしていない（その場合は `.\pandoc-3.14\pandoc.exe`）。`dir` で `pandoc.exe` がどこにあるか確認してください |
| `tar: Error opening archive` | ファイル名の打ち間違いか、今いるフォルダが違います。`dir` で名前をコピーして使ってください |
| ハッシュ値の比較が `False` | ダウンロードが途中で切れたか、別のファイルです。`.msi` や別の版をダウンロードしていないか、ファイル名を確認してからダウンロードし直してください |
| `pandoc: progress-report.docx: withBinaryFile: permission denied` のようなエラー | Word でそのファイルを開いたままです。Word を閉じてから実行してください |
| 変換結果の日本語が文字化けする | Markdown ファイルが UTF-8 で保存されていない可能性があります。pandoc は入力も出力も UTF-8 を前提にしています [8]。自分で書いたファイルなら、メモ帳の「名前を付けて保存」で文字コード欄を **UTF-8** にして保存し直してください。HTML の場合は `-s` の付け忘れも疑ってください |
| `[WARNING] ...` と表示された | 警告（注意）であって、エラーではありません。多くの場合ファイルはできています。内容を読んで、気になったら Issues で検索しましょう |
| PDF に変換したい | pandoc は PDF を作るときに LaTeX という別の組版ソフトを使います。Windows では MiKTeX を入れるよう公式に案内されています [4]。慣れるまでは、Word に変換してから Word の「名前を付けて保存 → PDF」で十分です |
| それでも解決しない | pandoc の Issues（https://github.com/jgm/pandoc/issues）や Discussions で同じ症状を検索してみましょう |

---

## 次に試すならこれ（2 つ）

どちらも「Releases から `.zip` を取ってきて展開して動かす」型がそのまま使えます。

### 1. ripgrep: 大量のファイルから一瞬で文字を探す

- リポジトリ: https://github.com/BurntSushi/ripgrep （実行ファイルの名前は `rg.exe`）
- 何をする道具か: フォルダの中を丸ごと、正規表現（02 の `^hsa` のような検索パターン）で検索します。`.gitignore` に書かれたファイルや、隠しファイル、バイナリファイル（画像など）は自動で飛ばしてくれます [9]。
- 研究生活での使いどころ: 「去年のノートのどこかに書いたプライマーの名前」「たくさんの解析スクリプトのうち、どれでこの関数を使ったか」を探す。
- 選ぶファイル（16.0.0 の場合）: **`ripgrep-16.0.0-x86_64-pc-windows-msvc.zip`** [10]
  - ここでも `x86_64` が「x64」の意味です。`pc-windows` が Windows。
  - `msvc` と `gnu` の 2 種類があります。これは**どの道具を使って作ったか（コンパイラ）**の違いで、Windows では Microsoft の道具（MSVC）で作った `msvc` 版を選ぶのが無難です。
  - `aarch64` は ARM（`arm64` の別名）、`i686` は古い 32 ビットの PC 用です。
  - `.sha256` で終わるファイルは、**ハッシュ値だけが書かれた小さなファイル**です。道具本体ではありません。
- 中身: `ripgrep-16.0.0-x86_64-pc-windows-msvc` フォルダの中に `rg.exe` と説明書（`doc\GUIDE.md` など）が入っています（Claude が一覧表示で確認）。
- 最初のコマンドの例: `.\rg.exe --version`、`.\rg.exe "let-7" C:\Users\yuu\Documents\` （フォルダ内の全ファイルから `let-7` を含む行を探す）

### 2. FFmpeg: 動画・音声の変換

- 配布元: https://github.com/FFmpeg-Builds/FFmpeg-Builds （旧 `BtbN/FFmpeg-Builds`。URL を開くとこちらに転送されます）
- 何をする道具か: 動画・音声のほぼあらゆる形式を変換・切り出し・圧縮できます。
- 研究生活での使いどころ: 発表スライドに貼る顕微鏡のタイムラプス動画を小さくする、学会発表の練習を録画した動画から音声だけを取り出す。
- **注意: 公式（ffmpeg.org）が配っているのはソースコードだけです。** 公式サイトのダウンロードページに「FFmpeg はソースコードのみを提供している。以下はコンパイル済みのものを提供しているリンク」と書かれており [11]、実行ファイルは第三者が作ったものを使います。
  **「公式のリポジトリ」と「実行ファイルの配布元」が別**というのは、pandoc や SeqKit にはなかった点です。配布元が信頼できるか（公式サイトから案内されているか、多くの人が使っているか）を確かめる練習になります。
- 選ぶファイル: **`ffmpeg-master-latest-win64-gpl.zip`**（196 MB）[12]
  - ここでは `win64` が「Windows・x64」の意味です。またしても別の呼び方です。
  - `winarm64` は ARM の PC 用。`shared` が付いたものは部品が別ファイルに分かれている版なので、付いていないほうが扱いやすいです。
  - `gpl` と `lgpl` はライセンス（使ってよい条件）の違いです。個人で使う分にはどちらでもかまいませんが、`gpl` のほうが使える機能が多いです。
  - `checksums.sha256` は全ファイルのハッシュ値の一覧です。

> Claude が確認できたこと・できなかったこと: どちらもファイル名とハッシュ値は Releases のページで確認し、ripgrep は zip の中身の一覧も確かめました。
> FFmpeg の zip の中身と、両方の実行ファイルを実際に動かすことは確認していません。

---

## 考察: SeqKit のときとの共通点・相違点

### 共通点: 「GitHub の作法」は分野を問わない

ゲノム解析の SeqKit と、文書変換の pandoc は、**目的はまったく違うのに、使い始めるまでの手順はほぼ同じ**でした。

| 手順 | SeqKit（02） | pandoc（04） |
| --- | --- | --- |
| どこで入手するか | Releases | Releases |
| 何を読んで判断するか | README、ドキュメント | README、INSTALL.md |
| 展開する道具 | `tar` | `tar` |
| どう動かすか | `.\seqkit.exe` | `.\pandoc.exe` |
| 困ったときにどこを見るか | Issues | Issues、Discussions |

01〜03 で身につけた「README を読む → Releases で自分の PC に合う版を選ぶ → 展開する → `.\` で動かす → `--help` を見る → 困ったら Issues」という流れは、**分野が変わってもそのまま通用する**と考えます。
研究室の外の道具（文書作成、検索、動画）にも同じ手順で手を伸ばせることが、GitHub を使えるようになったことの一番の効果かもしれません。

### 相違点 1: 名前の付け方は作者ごとにバラバラ

| 意味 | SeqKit | pandoc | ripgrep | FFmpeg-Builds |
| --- | --- | --- | --- | --- |
| Windows・x64 | `windows_amd64` | `windows-x86_64` | `x86_64-pc-windows-msvc` | `win64` |
| macOS | `darwin` | `macOS` | `apple-darwin` | （配布なし） |
| ARM | `arm64` | `arm64` | `aarch64` | `winarm64` |
| 圧縮形式（Windows 用） | `.tar.gz` | `.zip` | `.zip` | `.zip` |

**同じ意味の版でも、4 つの道具で 4 通りの書き方**がありました。だから「`amd64` を探す」と単語で覚えるのではなく、**「OS の名前」と「CPU の名前」の 2 つの部分から成り立っている**という構造で覚えるほうが、次の道具でも迷わずに済むと考えます。
03 の表に、`x86_64` = `x64` = `amd64`、`aarch64` = `arm64` という別名を足しておくと便利です。

### 相違点 2: コマンドの形が違う

| | SeqKit | pandoc |
| --- | --- | --- |
| 形 | 道具 + **サブコマンド**（`stats`、`grep`）+ ファイル | 道具 + **オプション**（`-o`、`-f`）+ ファイル |
| バージョン表示 | `version` | `--version` |
| 結果の出し先 | 何も指定しないと**画面**に表示 | `-o` で**ファイル**に書き出す（指定しないと画面に HTML が出る [8]） |

SeqKit は「1 つの道具の中にたくさんの作業がある」形、pandoc は「変換という 1 つの作業を、オプションで細かく調整する」形です。
それでも「道具・何をするか・何に対してか」という 03 の 9 節の 3 部構成で読めることに変わりはありません。

### 相違点 3: インストーラという選択肢がある

SeqKit には `.exe` 1 個しかありませんでしたが、pandoc には `.zip` と `.msi`（インストーラ）の両方がありました。
これは、pandoc が**プログラミングをしない人にも広く使われている**ことの表れだと考えます（インストーラなら、コマンドを知らなくても導入できるからです）。

### 考察: Markdown + pandoc は「進捗報告を Git で管理する」ことにつながる

Word ファイル（`.docx`）の正体は、**XML という文字のファイルをいくつも zip で固めたもの**です（Office Open XML という国際規格で決められています [13]）。
実際、pandoc が作った `progress-report.docx` に対して `tar -tf progress-report.docx` と打つと、`word/document.xml` などのファイルが中に入っているのが見えます（Claude がクラウド環境で作った `.docx` で確認しました）。

zip で固められているため、Git は Word ファイルの**どこが変わったかを行ごとに示すことができません**。GitHub Desktop の Changes で見ても「バイナリファイルが変わった」としか分かりません。
一方、Markdown はただの文字のファイルなので、**どの行をいつ書き換えたかが Git にすべて記録され、プルリクエストで差分を見てもらえます**。

研究データや解析コードを Git で管理することの利点は、論文でも紹介されています [14]。
進捗報告やレポートも、**「Markdown で書いて GitHub で管理し、提出するときだけ pandoc で Word にする」**という流れにすると、

- 先週の GM 資料から何を書き足したかがすぐに分かる、
- 先輩や先生にプルリクエストで添削してもらえる、
- 研究室の書式は `custom-reference.docx` で毎回そろう、

という利点があると考えます。次の GM 資料を、試しにこの流れで作ってみるのも良い練習になりそうです。

---

## 参考文献

1. pandoc README. https://github.com/jgm/pandoc/blob/main/README.md （公式サイト: https://pandoc.org/ ）
2. jgm/pandoc Releases – pandoc 3.14（2026-11-12 公開。Assets の一覧とハッシュ値）. https://github.com/jgm/pandoc/releases/tag/3.14
3. jgm/pandoc. `.github/workflows/release-candidate.yml`（Windows 用の配布ファイルを作る設定。`osarch: "windows-x86_64"`）. https://github.com/jgm/pandoc/blob/main/.github/workflows/release-candidate.yml
4. pandoc. Installing pandoc（INSTALL.md の Windows の節）. https://pandoc.org/installing.html （リポジトリ内: https://github.com/jgm/pandoc/blob/main/INSTALL.md ）
5. Microsoft Learn. Get-FileHash（Microsoft.PowerShell.Utility）. https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/get-filehash
6. Microsoft Learn. about_Comparison_Operators（PowerShell）. https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_comparison_operators
7. libarchive. bsdtar(1) manual page. https://man.archlinux.org/man/bsdtar.1.en （03 の文献 4 と同じ）
8. pandoc User's Guide（MANUAL）. https://pandoc.org/MANUAL.html — 参照した節: Specifying formats（拡張子からの形式の推定）、Character encoding（UTF-8）、`-s/--standalone`、`--reference-doc`、`--wrap`、Extension: `east_asian_line_breaks`、Metadata blocks。展開した `pandoc-3.14\MANUAL.html` でも同じ内容を読めます
9. ripgrep README. https://github.com/BurntSushi/ripgrep/blob/master/README.md
10. BurntSushi/ripgrep Releases – 16.0.0（2026-11-22 公開）. https://github.com/BurntSushi/ripgrep/releases/tag/16.0.0
11. FFmpeg. Download FFmpeg. https://ffmpeg.org/download.html
12. FFmpeg-Builds Releases – latest（2026-11-28 時点）. https://github.com/FFmpeg-Builds/FFmpeg-Builds/releases/tag/latest
13. Ecma International. ECMA-376: Office Open XML File Formats（ISO/IEC 29500 と同じ内容）. https://ecma-international.org/publications-and-standards/standards/ecma-376/
14. Perez-Riverol Y, Gatto L, Wang R, et al. Ten Simple Rules for Taking Advantage of Git and GitHub. *PLoS Comput Biol*. 2016;12(7):e1004947. https://doi.org/10.1371/journal.pcbi.1004947

### 確認についての注記
- **Claude が確認したこと**: Releases に並ぶファイル名・ハッシュ値（pandoc 3.14、ripgrep 16.0.0、FFmpeg-Builds latest）、pandoc と ripgrep の Windows 用 zip の中身の一覧、pandoc の zip のハッシュ値（ダウンロードして計算し、Releases の値と一致）。変換コマンドの動き（③ の空白、④ の `-s`、⑤ の参照用 docx の書き出し、⑥ の逆変換）は、クラウド環境の **Linux 版 pandoc 3.1.3** で確かめました。
- **確認できなかったこと**: Claude の環境は Linux なので、**Windows 版の pandoc.exe 3.14 を実際に動かすことはできていません**。PowerShell での表示（`Get-FileHash` の出力の形、エラーメッセージの文面）は公式ドキュメントにもとづく予想です。違う表示が出たら、そのまま教えてください。
- 練習用サンプル（`samples/04-progress-report.md`）の数値は架空のものです。
