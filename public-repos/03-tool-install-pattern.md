# 公開リポジトリからツールを導入するときの共通手順

作成: 2026-11-29 / 対象: 五十嵐 雄 / 前提: [02 の SeqKit 入門手順](./02-seqkit-handson.md) を一度やったことがある

02 の手順で SeqKit を導入し、`.\seqkit.exe version` でバージョンが表示されるところまで進みました。
その途中で出た質問と答えを、**ほかのツールにも使える「型」**としてまとめ直したのがこの文書です。
次に別のツールを入れるときは、この順番をなぞれば迷わずに済むはずです。

---

## 1. 共通の型（5 ステップ）

```
① 配布ページ（GitHub の Releases）で、自分の PC に合う版を選んでダウンロード
② 作業フォルダ（クローンしたリポジトリとは別の場所）に置く
③ そのフォルダで PowerShell を開く
④ tar -xzf で展開する
⑤ .\ツール名.exe version で動作確認する
```

SeqKit の場合は、次のようになります。

```powershell
tar -xzf seqkit_windows_amd64.exe.tar.gz   # ④ 展開
.\seqkit.exe version                       # ⑤ 動作確認
```

この型が使えるのは、SeqKit のように**「ダウンロードしてすぐ動く 1 個の実行ファイル」**として配布されているツールです。
SeqKit の公式ドキュメントでは、Go 言語で書かれた「静的リンクされた実行ファイル（statically-linked executable binary）」を配布していると説明されています [1]。
「静的リンク」とは、動くのに必要な部品を全部 1 つのファイルに詰め込んであるという意味です。だから、ほかに何もインストールしなくても動きます。

---

## 2. 版の選び方: ファイル名の読み方

Releases には、OS（基本ソフト）と CPU（計算する部品）の組み合わせごとにファイルが並んでいます。
ファイル名は `ツール名_OS_CPU.拡張子` の形になっていることが多いです。

| ファイル名に含まれる語 | 意味 | 例 |
| --- | --- | --- |
| `windows` | Windows 用 | |
| `darwin` | **macOS 用**（macOS の中心部分の名前が Darwin なので） | Mac |
| `linux` | Linux 用 | 研究室のサーバー、WSL |
| `amd64` | **一般的な PC の CPU（x64 とも呼ぶ）**。Intel・AMD どちらの CPU でもこれ | 大多数のノート PC・デスクトップ |
| `arm64` | ARM 系の CPU | Surface Pro X、Snapdragon 搭載 PC、Apple M1 以降の Mac |

> 注意: `amd64` という名前ですが、Intel の CPU でもこちらを選びます。歴史的に AMD 社が先にこの方式を作ったので、この名前が残っています。

つまり、ほとんどの Windows PC では **`windows` と `amd64` の両方を含むファイル**を選びます。SeqKit なら `seqkit_windows_amd64.exe.tar.gz` です。

### 実際にあった取り違え
今回、最初に `darwin`（macOS 用）を、次に `arm64`（ARM 用）を選んでしまい、2 回やり直しになりました。
どちらも「Windows で amd64」以外の組み合わせなので、展開しても PC が実行してくれません。

### 自分の PC がどれか確かめる方法
Windows の **設定 → システム → バージョン情報** を開き、「**システムの種類**」を見ます [2]。

| 表示 | 選ぶファイル |
| --- | --- |
| `64 ビット オペレーティング システム、x64 ベース プロセッサ` | `windows_amd64` |
| `64 ビット オペレーティング システム、ARM ベース プロセッサ` | `windows_arm64` |

---

## 3. 作業フォルダを分ける理由

GitHub Desktop でクローンしたフォルダ（例: `Documents\GitHub\seqkit`）は、Git が**中身の変化をすべて見張っている**場所です。
そこにダウンロードした `.tar.gz` や展開した `.exe` を置くと、GitHub Desktop の **Changes** タブに「新しいファイルが増えました」と表示されます。
自分で編集したわけではないのに変更が出てくるので、何を記録すべきか分からなくなります。

そこで、

- **借りてきたリポジトリ（クローン）**: 読むだけ。練習用データなどをコピーして持ち出す元。
- **作業フォルダ（例: `Documents\seqkit-practice`）**: ツールとデータを置いて実際に作業する場所。

と役割を分けておくと安全です。

---

## 4. PowerShell を目的のフォルダで開く方法

PowerShell は「今いる場所（カレントディレクトリ）」を基準にファイルを探します。だから、**作業フォルダを「今いる場所」にした状態で開く**のが楽です。

### 方法 A: アドレス欄に `powershell` と入力する（おすすめ）
1. エクスプローラーで作業フォルダを開く。
2. 上のアドレス欄をクリックする。
3. **Ctrl + A で中の文字を全部選択してから** `powershell` と入力し、Enter。

> 実際にあった失敗: Ctrl + A をせずに入力したため、もともとのフォルダの場所の後ろに `powershell` が**付け足されて**しまい、
> 「そんな場所はない」という扱いになって開けませんでした。必ず全選択して、文字を置き換えてください。

### 方法 B: 右クリックから開く
- **Windows 11**: フォルダの何もないところを右クリック →「ターミナルで開く」。
- **Windows 10**: **Shift キーを押しながら**フォルダの何もないところを右クリック →「PowerShell ウィンドウをここで開く」。

### 開けたかの確認
最初の行が `PS C:\Users\...\seqkit-practice>` のように、**作業フォルダの名前で終わっていれば**成功です。

---

## 5. `tar` の読み方

`tar` は、複数のファイルを 1 つにまとめたり（アーカイブ）、それを元に戻したりする道具です。
Windows 10（1803）以降には最初から入っています [3]。中身は libarchive という部品で作られた `bsdtar` で、オプションの意味はその公式マニュアルに書かれています [4]。

```powershell
tar -xzf seqkit_windows_amd64.exe.tar.gz
```

| 文字 | 英語 | 意味 |
| --- | --- | --- |
| `x` | e**x**tract | 中身を**取り出す** |
| `z` | g**z**ip | gzip という圧縮を**解きながら**扱う |
| `f` | **f**ile | 次に書く名前の**ファイルを対象にする** |

`-xzf` は `-x -z -f` をまとめて書いたものです。
（新しい版の tar は圧縮形式を自動で判別するので、`z` を省いても動くことが多いですが、付けておくと意味がはっきりします [4]）

### 取り出す前に中身を見る: `-tzf`
`x`（取り出す）の代わりに **`t`（lis**t**、一覧を表示）**を使うと、**何も取り出さずに中身の一覧だけ**を見られます [4]。

```powershell
tar -tzf seqkit_windows_amd64.exe.tar.gz
```

SeqKit v2.14.0 の Windows 版では、表示は次の 1 行だけでした（Claude が同じファイルで確認）。

```
seqkit.exe
```

### 注意: `-x` は中身を全部取り出す
`tar -xzf` は、アーカイブに入っているものを**すべて**今いるフォルダに取り出します。
今回は `seqkit.exe` 1 個だけだったので問題ありませんでしたが、ツールによってはフォルダごと、あるいは数十個のファイルが出てくることもあります。
**知らないツールのときは、先に `-tzf` で中身を見てから `-xzf` で取り出す**のがおすすめです。

---

## 6. 「沈黙は成功」

`tar -xzf ...` を実行すると、何も表示されずに次の入力待ち（`PS ...>`）に戻ります。
これは失敗ではなく、**成功したので言うことがない**という意味です。

コマンドの世界には「**うまくいったときは何も言わない。問題があったときだけ知らせる**」という古くからの習慣があります（Unix の考え方で「Rule of Silence（沈黙のルール）」と呼ばれます [5]）。
だから、

- 何も表示されない → たぶん成功。`dir` でファイルができたか確かめる。
- 赤い文字や `error` などが出る → 失敗。メッセージを読む。

と判断します。逆に `version` のように「表示すること自体が目的」のコマンドでは、ちゃんと結果が出ます。

---

## 7. ダブルクリックで開けるか（Windows のバージョンによる違い）

| 環境 | `.tar.gz` をダブルクリックで開けるか |
| --- | --- |
| Windows 10 | **開けない**。エクスプローラーが標準で扱えるのは `.zip` だけ |
| Windows 11（2023 年秋の 23H2 以降） | 開ける。`.tar.gz`、`.7z`、`.rar` などに標準で対応 [6] |
| 7-Zip などの圧縮ソフトを入れた PC | 開ける（Windows のバージョンに関係なく） |

PowerShell の `tar` コマンドなら、Windows 10 でも 11 でも同じように使えます。どの PC でも通じる方法として、この手順では `tar` を使っています。

---

## 8. データの `.gz` は解凍しなくてよい

ややこしいのですが、`.gz` には 2 種類の役目があります。

| ファイル | 中身 | 解凍は必要？ |
| --- | --- | --- |
| `seqkit_windows_amd64.exe.tar.gz` | **道具**（実行ファイル）を包んだもの | **必要**（tar で取り出さないと実行できない） |
| `hairpin.fa.gz`、`Illimina1.8.fq.gz` | **データ**（配列）を圧縮したもの | **不要**（ツールがそのまま読める） |

SeqKit の README には、gzip・xz・zstd・bzip2・lz4 で圧縮された入出力ファイルにそのまま対応していると書かれています [7]。
fastp など多くのバイオインフォマティクスのツールも `.fq.gz` をそのまま読み書きできます [8]。
シーケンスデータは数 GB〜数十 GB になることも多いので、**圧縮したまま扱うのが普通**です。わざわざ解凍すると、ディスクの容量を何倍も使ってしまいます。

---

## 9. コマンドの構造の読み方

題材:

```powershell
.\seqkit.exe stats hairpin.fa.gz Illimina1.8.fq.gz
```

> ファイル名に注意: SeqKit の練習データは `Illimina1.8.fq.gz` という名前です（Ill**u**mina ではなく Ill**i**mina。作者のつづりのまま）。
> `Illumina1.8.fq.gz` と打つと「ファイルが見つからない」というエラーになります。`dir` で表示された名前をコピーして使うのが確実です。

### 全体は 3 部構成

| 部分 | 役割 | たとえると |
| --- | --- | --- |
| `.\seqkit.exe` | **道具の名前**（どのプログラムを使うか） | 包丁 |
| `stats` | **何をするか**（サブコマンド） | 「切る」「むく」などの作業 |
| `hairpin.fa.gz Illimina1.8.fq.gz` | **何に対してか**（材料となるファイル。スペースで区切って複数並べられる） | 野菜 |

この 3 つが**それぞれ独立している**のが、コマンドの基本の形です。

- `stats` を `grep` に変えれば、**同じデータに別の仕事**をさせられる。
- ファイル名を変えれば、**同じ仕事を別のデータ**にさせられる。

### 道具と材料は別物
`seqkit.exe` の中に `hairpin.fa.gz` などのファイルが入っているわけではありません。
`seqkit.exe` は**道具だけ**が入ったファイルで、データは作業フォルダに別に置いてあります。
コマンドは「この道具で、この作業を、このファイルに対してやって」と**その場で組み合わせて**頼むものです。だから、自分の研究のデータを同じフォルダに置けば、同じ道具でそのまま解析できます。

### `.\` の意味

| 記号 | 意味 |
| --- | --- |
| `.` | **今いるフォルダ** |
| `\` | フォルダの**階層の区切り**（`C:\Users\yuu` の `\` と同じ） |
| `.\` | 合わせて「**今いるフォルダの中の**」 |
| `..` | **一つ上のフォルダ**。`cd ..` と打つと一つ上に戻れる |

### 実行ファイルには `.\` が必要、データファイルには不要
- **実行ファイル（`seqkit.exe`）**: PowerShell は、名前だけを打たれると**あらかじめ登録された置き場（環境変数 `Path` に書かれたフォルダ）だけ**を探し、今いるフォルダは探しません。だから `.\` を付けて場所をはっきり示す必要があります [11]。
  - これは**安全のための仕様**です。もし今いるフォルダも勝手に探すと、ダウンロードしてきたフォルダに、いつも使うコマンドと同じ名前（例: `git.exe`）の悪意あるプログラムが紛れていた場合に、いつものコマンドのつもりでうっかり実行してしまうおそれがあるからです [11]。
- **データファイル（`hairpin.fa.gz` など）**: こちらは PowerShell ではなく seqkit が開くファイルで、名前だけ書けば**今いるフォルダから**探されます。`.\` は要りません（付けても動きます）。

つまり、**`.\` が必須なのは「プログラムを動かすとき」だけ**です。

### `stats` は「数えて要約する」仕事
`stats` は **statistics（統計）** の略で、本数・長さの合計・最小・平均・最大などを**数えて 1 行にまとめる**仕事です。
配列そのものを表示する命令ではありません。配列を見たいときは `head`（先頭の数本を表示）や `seq` を使います（[02 の手順書](./02-seqkit-handson.md) の ④）。

### 使える「作業」の一覧を見る

```powershell
.\seqkit.exe --help
```

`--help` を付けると、サブコマンド（`stats`、`grep`、`seq` など）の一覧と短い説明が表示されます。
さらに `.\seqkit.exe stats --help` のように**サブコマンドの後ろ**に付けると、その作業で使えるオプションの説明が出ます [1]。
知らないツールに出会ったら、まず `--help` を見るのが近道です。

---

## 考察: この先の見通し（WSL と conda）

今回の「Releases から exe を落として tar で展開する」方法は、**Windows 用の実行ファイルが配布されているツール**でしか使えません。
01 の文書で見たように、fastp は Windows 用のファイルが配られておらず、Windows で使おうとして困った報告が Issues（#479, #488）に出ていました。
ゲノム解析のツールは Linux 向けに作られているものが多いので、いずれ次の 2 つに移っていくことになると考えます。

1. **WSL（Windows Subsystem for Linux）**: Windows の中で Linux を動かす Microsoft 公式の仕組みです。PowerShell で `wsl --install` と入力するだけで導入できると公式ドキュメントに書かれています [9]。WSL の中では `linux_amd64` の版が使えるので、fastp のような Linux 専用ツールも動かせます。研究室のサーバーも Linux であることが多いので、そこでの練習にもなります。
2. **conda（Bioconda）**: ツールを 1 行のコマンドで入れてくれる「インストールの自動化」の仕組みです。Bioconda はその生命科学向けの配布元で、論文によると数千のツールを提供しています [10]。SeqKit も fastp も Bioconda から入れられます（`conda install -c bioconda seqkit` など） [1, 8]。ただし Bioconda は Linux と macOS 向けなので、Windows では WSL の中で使うことになります。

今日身につけた「版を選ぶ → 置く → 展開する → `version` で確かめる」という流れは、conda が裏で自動でやっていることそのものです。
手作業で一度やったことで、conda や WSL を使うときに「中で何が起きているのか」が分かるようになったはずです。
まずは WSL を入れて、02 と同じ SeqKit の練習を Linux 版でもう一度やってみるのが、無理のない次の一歩だと考えます。

---

## 参考文献

1. SeqKit 公式ドキュメント – Download / Installation. https://bioinf.shenwei.me/seqkit/download/ （論文: Shen W, Sipos B, Zhao L. SeqKit2. *iMeta*. 2024;3:e191. https://doi.org/10.1002/imt2.191）
2. Microsoft サポート. Windows デバイスに関する情報を確認する（Find information about your Windows device）. https://support.microsoft.com/help/13443
3. Microsoft Command Line Blog. Tar and Curl Come to Windows! (2017-12-19). https://devblogs.microsoft.com/commandline/tar-and-curl-come-to-windows/
4. libarchive. bsdtar(1) manual page. https://man.archlinux.org/man/bsdtar.1.en
5. Raymond ES. *The Art of Unix Programming*. Addison-Wesley; 2003. Chapter 1 “Rule of Silence”. http://www.catb.org/esr/writings/taoup/html/ch01s06.html
6. Tom's Hardware. Windows 11 Adds Support for 11 Additional Zip and Archive Formats (2023). https://www.tomshardware.com/news/windows-11-adds-support-for-11-additional-archive-formats
7. SeqKit README – Features. https://github.com/shenwei356/seqkit/blob/master/README.md
8. fastp README. https://github.com/OpenGene/fastp/blob/master/README.md （論文: Chen S, et al. *Bioinformatics*. 2018;34(17):i884–i890. https://doi.org/10.1093/bioinformatics/bty560）
9. Microsoft Learn. How to install Linux on Windows with WSL. https://learn.microsoft.com/windows/wsl/install
10. Grüning B, Dale R, Sjödin A, et al. Bioconda: sustainable and comprehensive software distribution for the life sciences. *Nat Methods*. 2018;15:475–476. https://doi.org/10.1038/s41592-018-0046-7
11. Microsoft Learn. about_Command_Precedence（PowerShell）. https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_command_precedence

### 確認についての注記
- 5 の `tar -tzf` の結果（`seqkit.exe` 1 個だけ）は、Claude がクラウド環境で同じ v2.14.0 のファイルを一覧表示して確かめました。
- 7 の Windows 11 の対応状況は、ニュース記事 [6] にもとづいています。お使いの Windows の版によって違う場合があります。
