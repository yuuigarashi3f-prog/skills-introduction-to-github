# ゲノム学で使える公開リポジトリ 3 選（読み方ガイド）

作成: 2026-11-29 / 対象: 五十嵐 雄（GitHub 初学者・ゲノム学研究室）

この文書では、ゲノム学の研究室で実際によく使われる公開リポジトリを 3 つ選び、
「何をする道具か」「リポジトリ画面のどこに何が書いてあるか」を解説します。
内容は 2026-11-29 時点の各リポジトリの README と Issues を実際に読んで書いています。

---

## 0. 公開リポジトリを読むときの共通の見どころ

どのリポジトリでも、だいたい次の場所に決まった情報があります。

| 場所 | 書いてあること | 見るタイミング |
| --- | --- | --- |
| **README.md**（トップページ下に表示） | 何をする道具か、インストール方法、使い方、引用方法 | 最初に必ず読む |
| **About**（右上の欄） | 一行説明、公式サイトへのリンク、ライセンス | どんな道具かをざっと知りたいとき |
| **Releases**（右側の欄） | 完成版のダウンロードファイル（実行ファイル）と変更点 | 道具を使いたいとき |
| **Issues** タブ | 不具合報告・質問・機能要望の掲示板 | エラーが出たとき、同じ悩みの人を探すとき |
| **Pull requests** タブ | コードの変更提案 | 開発に参加したいとき |
| **LICENSE** ファイル | 使ってよい条件 | 論文・研究で使う前 |
| **Citation / Please cite** の節 | 論文で使ったときに引用すべき文献 | 論文・発表を書くとき |

> 豆知識: 研究用ツールの README には、ほぼ必ず「この論文を引用してください（Please cite）」という節があります。
> ツールを使って論文や発表をするときは、ここに書かれた文献を引用するのがマナーです。

---

## 1. SeqKit（`shenwei356/seqkit`）— FASTA/FASTQ の「十徳ナイフ」

- リポジトリ: https://github.com/shenwei356/seqkit
- 公式ドキュメント: https://bioinf.shenwei.me/seqkit/
- 論文: Shen W, Sipos B, Zhao L. (2024) SeqKit2: A Swiss Army Knife for Sequence and Alignment Processing. *iMeta* 3: e191. https://doi.org/10.1002/imt2.191 [1]
- ライセンス: MIT（README の License 節）

### 何をする道具か
配列ファイル（FASTA / FASTQ）を扱うための道具です。README の表によると **39 個のサブコマンド**があり、例えば次のようなことができます [1, README]。

- `stats`: 配列の本数、長さの合計・最小・最大、N50、Q20%/Q30% などの統計
- `grep`: 名前や配列のパターン（ミスマッチ許容つき）で配列を検索して抜き出す
- `locate`: 配列の中でモチーフがどこにあるか（位置）を調べる
- `seq` / `fq2fa` / `translate`: 配列の変換（逆相補鎖、FASTQ→FASTA、翻訳など）
- `sample` / `rmdup` / `split`: 間引き、重複除去、分割

### 画面のどこに何があるか
- **README 冒頭**: ブラウザで試せるチュートリアル（sandbox.bio）へのリンク、ドキュメントへのリンク、引用すべき論文（DOI バッジ）。
- **README「Features」節**: 「依存関係なし・コンパイル不要」で Linux/Windows/macOS 用の実行ファイルが配布されていると書かれています。
- **README「Installation」節 → Method 1**: Download Page（Releases）から実行ファイルを入手する方法。
- **Releases**: 最新版は **v2.14.0（2026-09-24）**。`seqkit_windows_amd64.exe.tar.gz` という Windows 用ファイルがあります（ドキュメントの Download ページで確認）。
- **`tests/` フォルダ**: 練習に使えるサンプルデータ（miRBase の `hairpin.fa.gz`、Illumina の `Illimina1.8.fq.gz` など）が入っています。→ [02 の手順書](./02-seqkit-handson.md)で使います。

### Issues から読み取れること
GitHub の検索で数えると、Issue は合計 546 件、そのうち **未解決（open）は 6 件だけ**で、540 件が解決済み（closed）です（2026-11-29 時点）。
最近も #619（2026-10）のような不具合報告が閉じられており、作者が活発に対応していることが分かります。
README の Contact 節にも「バグ報告・機能提案・質問は Issue を作って」と書かれています。

### 選んだ理由
1. **Windows でそのまま動く**実行ファイルが公式に配布されている（後述の fastp との大きな違い）。
2. どのゲノム解析でも最初に触る FASTA/FASTQ を扱うので、研究室の作業に直結する。
3. サンプルデータがリポジトリ内にあり、**クローン（GitHub Desktop の練習）→実行**まで一続きで体験できる。

---

## 2. fastp（`OpenGene/fastp`）— シーケンスリードの品質管理

- リポジトリ: https://github.com/OpenGene/fastp
- 論文（README の citations 節より）:
  - Chen S, Zhou Y, Chen Y, Gu J. (2018) fastp: an ultra-fast all-in-one FASTQ preprocessor. *Bioinformatics* 34(17): i884–i890. https://doi.org/10.1093/bioinformatics/bty560 [2]
  - Chen S. (2023) Ultrafast one-pass FASTQ data preprocessing, quality control, and deduplication using fastp. *iMeta* 2: e107. https://doi.org/10.1002/imt2.107 [3]
  - Chen S. (2025) fastp 1.0: An ultra-fast all-round tool for FASTQ data quality control and preprocessing. *iMeta* 4(5): e70078. https://doi.org/10.1002/imt2.70078 [4]

### 何をする道具か
次世代シーケンサー（Illumina NovaSeq、MGI など）から出てきた **FASTQ の前処理と品質管理**を 1 本で行う道具です [2]。README の features 節によると、

- 低品質リードや短すぎるリードの除去（フィルタ）
- アダプター配列の**自動検出**と除去
- NovaSeq/NextSeq に多い 3' 末端の polyG の除去
- 処理前後の品質を 1 枚の HTML レポートにまとめる（FastQC のようなグラフ）

などができます。長いリード（Nanopore, PacBio）用には別の `fastplong` を使うよう README 冒頭に書かれています。

### 画面のどこに何があるか
- **README 冒頭**: 引用すべき論文、目次（features / simple usage / get fastp / all options …）。
- **「examples of report」節**: 実際の HTML レポートの見本へのリンク。どんな結果が出るのかを先に見られます。
- **「get fastp」節**: Bioconda でのインストール、**Linux 用**のビルド済みファイル、ソースからのビルド手順。
- **「all options」節**: 全オプションの一覧（`fastp --help` と同じ内容）。

### Issues から読み取れること
Issue は合計 613 件、未解決が 392 件（2026-11-29 時点）と多めです。利用者が多いぶん質問・要望も多いことを示しています。
初学者として注目したいのは次の 2 件です。

- **#479「Windows use」**（2023-04）: 「Linux の仮想環境なしで Windows で動かす方法は？」という質問。
- **#488「Is it possible to install fastp in windows?」**（2023-05）: Windows 10 の conda で `PackagesNotFoundError` になったという報告。

つまり **fastp は Windows で直接使うのが難しい**ことが Issues から分かります。研究室のサーバー（Linux）や WSL（Windows 上の Linux 環境）で使うのが現実的です。
このように「自分の環境で使えるか」を Issues で事前に調べられるのが、公開リポジトリの便利なところです。

### 選んだ理由
RNA-seq・ChIP-seq・細菌ゲノムのリシーケンスなど、**シーケンスデータを扱う解析ならほぼ必ず最初に通る工程**（品質管理）の代表的なツールだからです。今すぐ Windows で動かすのは難しいものの、研究室のサーバーで使う日に備えて README の読み方を知っておく価値があります。

---

## 3. ggplot2（`tidyverse/ggplot2`）— R でグラフを描く

- リポジトリ: https://github.com/tidyverse/ggplot2
- 公式サイト: https://ggplot2.tidyverse.org
- 引用（リポジトリの `inst/CITATION` ファイルに記載）: Wickham H. (2016) *ggplot2: Elegant Graphics for Data Analysis*. Springer-Verlag New York. ISBN 978-3-319-24277-4 [5]

### 何をする道具か
統計ソフト R のパッケージで、論文品質のグラフを描くための道具です。README の Overview 節によると「The Grammar of Graphics（グラフィックスの文法）」という考え方に基づき、**データ・変数と見た目の対応（aes）・図形の種類（geom）**を指定すると、細部は自動で整えてくれます。
例えば細菌の増殖曲線（時間 vs OD600）を、株ごとに色分けして描くといった使い方ができます。

### 画面のどこに何があるか
- **README「Installation」**: `install.packages("ggplot2")` の 1 行で入る（R の公式リポジトリ CRAN から）。GitHub から開発版を入れる方法も併記。
- **README「Usage」**: `ggplot(mpg, aes(displ, hwy, colour = class)) + geom_point()` という最小例。
- **README「Learning ggplot2」**: 初学者向けの教材一覧（*R for Data Science* の可視化の章など）。
- **README「Getting help」**: 質問は Issues ではなく Posit Community や Stack Overflow へ、と案内しています。
- **`README.Rmd`**: 冒頭のコメントに「README.md は README.Rmd から自動生成されるので、そちらを編集して」とあります。大きなプロジェクトならではの工夫です。

### Issues から読み取れること
Issue は合計 4,480 件、未解決は 81 件（2026-11-29 時点）。件数は非常に多いのに未解決は少なく、大人数のチームで整理されていることが分かります。
最近の Issue（例: #6929, #6926）は凡例やフォントの細かい不具合で、**「使い方の質問」ではなく「不具合報告」が中心**です。Getting help 節の案内どおり、Issues は質問の場ではないという運用が守られています。

### 選んだ理由
GM（進捗報告）や GW（細菌の増殖メカニズムの発表）で**図を作る場面**に直結するからです。また、配布されるのが実行ファイルではなく R パッケージという点で、SeqKit・fastp とは違うタイプの公開リポジトリの例として比較できます。

---

## 4. 3 つの比較

| | SeqKit | fastp | ggplot2 |
| --- | --- | --- | --- |
| 用途 | FASTA/FASTQ の操作・統計 | FASTQ の品質管理・前処理 | グラフ作成（R） |
| 主な入手方法 | Releases の実行ファイル / conda | conda / Linux 用ファイル | `install.packages()`（CRAN） |
| Windows で直接使えるか | ○（公式配布あり） | △（Issues #479, #488 で困難との報告） | ○（R が動けば可） |
| 未解決 Issue / 全 Issue | 6 / 546 | 392 / 613 | 81 / 4,480 |
| 引用文献 | [1] | [2][3][4] | [5] |

### 考察
- **未解決 Issue の数だけで良し悪しは決まらない**。fastp の未解決数が多いのは、利用者が多く要望が集まりやすいこと、作者が少人数であることの両方が考えられます。一方 ggplot2 は総数が多くても未解決が少なく、チーム開発で整理されていることがうかがえます。ツールを選ぶときは「最近の Issue に返信がついているか」「最新 Release の日付」もあわせて見るとよいと考えます。
- **「自分の PC で動くか」は README より Issues のほうが正直に分かる**ことがある。fastp の README にはビルド済みファイルが「Linux users」向けとだけ書かれていますが、Windows で困った利用者の具体的な報告は Issues にありました。
- 初めて手を動かす題材としては、Windows でそのまま動き、練習データもそろっている **SeqKit が最適**と判断しました。次の文書 [02-seqkit-handson.md](./02-seqkit-handson.md) に手順をまとめています。

---

## 参考文献

1. Shen W, Sipos B, Zhao L. SeqKit2: A Swiss Army Knife for Sequence and Alignment Processing. *iMeta*. 2024;3:e191. https://doi.org/10.1002/imt2.191
2. Chen S, Zhou Y, Chen Y, Gu J. fastp: an ultra-fast all-in-one FASTQ preprocessor. *Bioinformatics*. 2018;34(17):i884–i890. https://doi.org/10.1093/bioinformatics/bty560
3. Chen S. Ultrafast one-pass FASTQ data preprocessing, quality control, and deduplication using fastp. *iMeta*. 2023;2:e107. https://doi.org/10.1002/imt2.107
4. Chen S. fastp 1.0: An ultra-fast all-round tool for FASTQ data quality control and preprocessing. *iMeta*. 2025;4(5):e70078. https://doi.org/10.1002/imt2.70078
5. Wickham H. *ggplot2: Elegant Graphics for Data Analysis*. Springer-Verlag New York; 2016. ISBN 978-3-319-24277-4. https://ggplot2.tidyverse.org

### 参照した一次情報（2026-11-29 閲覧）
- SeqKit README: https://github.com/shenwei356/seqkit/blob/master/README.md
- SeqKit Download ページ: https://bioinf.shenwei.me/seqkit/download/
- fastp README: https://github.com/OpenGene/fastp/blob/master/README.md
- fastp Issues #479: https://github.com/OpenGene/fastp/issues/479 / #488: https://github.com/OpenGene/fastp/issues/488
- ggplot2 README: https://github.com/tidyverse/ggplot2/blob/main/README.md
- ggplot2 CITATION: https://github.com/tidyverse/ggplot2/blob/main/inst/CITATION
- Issue 件数は GitHub の検索（`repo:<owner>/<name> is:issue` と `is:open`）で数えた値です。日々変わります。
