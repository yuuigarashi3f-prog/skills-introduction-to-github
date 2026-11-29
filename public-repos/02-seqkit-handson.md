# SeqKit を自分の PC で動かしてみる（Windows + GitHub Desktop）

作成: 2026-11-29 / 対象: 五十嵐 雄 / 所要時間の目安: 30〜45 分

[01 の読み方ガイド](./01-genomics-public-repos.md)で紹介した SeqKit [1] を使い、
**公開リポジトリをクローンする → 公開されている実行ファイルを入手する → 本物の配列データを解析する**
までを体験します。最後に、ヒトの microRNA の中から let-7 ファミリーを探します。

## この手順でやること（全体像）

```
GitHub 上の shenwei356/seqkit
   │
   ├─(A) GitHub Desktop で「クローン」 ──→ 練習用データ（tests フォルダ）が手元に来る
   │
   └─(B) Releases から seqkit.exe をダウンロード ──→ 道具が手元に来る
                         │
                         ▼
          (C) PowerShell で seqkit.exe に命令して、データを解析する
```

- **クローン**: リポジトリの中身（ファイルと変更履歴）を丸ごと自分の PC にコピーすること。
- **Releases**: 作者が「完成版」として配布しているファイル置き場。プログラムのソースコードではなく、すぐ動く実行ファイル（`.exe`）が置いてあります。

> 注意: SeqKit のリポジトリをクローンしても、あなたが SeqKit 本体を書き換える権限はありません。
> 「読む・使う」ためのコピーなので、安心して触ってください。

---

## 準備するもの

- Windows 10（バージョン 1803 以降）または Windows 11 の PC
- GitHub Desktop（インストール済み・ログイン済み）
- 空き容量: 1 GB 程度あると安心です（リポジトリは変更履歴も含むため数百 MB になる可能性があります）

---

## ステップ A: GitHub Desktop で SeqKit のリポジトリをクローンする

GitHub 公式の手順 [6] に沿って操作します。

1. GitHub Desktop を開く。
2. メニューの **File → Clone repository…** を選ぶ。
3. 上部のタブから **URL** を選ぶ。
4. 「Repository URL or GitHub username and repository」の欄に次を入力する:
   ```
   shenwei356/seqkit
   ```
   （`owner/name` の形。01 で説明した書き方です）
5. **Local path**（保存先）を確認する。初期値は `C:\Users\<あなたのユーザー名>\Documents\GitHub\seqkit` のような場所です。この場所をメモしておきます。
6. **Clone** を押す。ダウンロードが終わるまで数分待ちます。

終わったら、GitHub Desktop の **Repository → Show in Explorer** でフォルダを開き、`tests` フォルダの中に次の 2 つがあることを確かめてください。

| ファイル | 中身 |
| --- | --- |
| `hairpin.fa.gz` | miRBase（microRNA のデータベース）Release 21 の、microRNA 前駆体（ヘアピン）配列 [7] |
| `Illimina1.8.fq.gz` | Illumina シーケンサーのリードの例（FASTQ 形式） |

`.gz` は圧縮ファイルという意味です。SeqKit は圧縮されたまま読めるので、解凍は不要です [1]。

> うまくいかないとき: クローンが重すぎる場合は、ブラウザで
> https://github.com/shenwei356/seqkit/tree/master/tests を開き、
> 各ファイルをクリック →「Download raw file」ボタン（↓のアイコン）で 2 つだけ保存しても続けられます。

---

## ステップ B: Releases から seqkit.exe を入手する

1. ブラウザで https://github.com/shenwei356/seqkit/releases を開く。
2. 最新版（2026-11-29 時点では **v2.14.0**）の **Assets** を開き、
   **`seqkit_windows_amd64.exe.tar.gz`** をダウンロードする。
   - ほとんどの Windows PC は `amd64` です。Surface など ARM の PC だけ `arm64` を選びます。
3. 作業用フォルダを作る。例: `ドキュメント` の中に `seqkit-practice` というフォルダ。
4. ダウンロードした `.tar.gz` と、ステップ A の `hairpin.fa.gz`・`Illimina1.8.fq.gz` を、すべて `seqkit-practice` にコピーする。

> なぜクローンしたフォルダで直接作業しないのか: クローンしたフォルダに新しいファイルを置くと、
> GitHub Desktop の「Changes」に変更として表示され、混乱のもとになるからです。
> 「借りてきたリポジトリはきれいなまま、作業は別フォルダで」が安全です。

---

## ステップ C-1: PowerShell を開いて、作業フォルダに移動する

PowerShell は、文字で PC に命令を出すための画面です。

1. エクスプローラーで `seqkit-practice` フォルダを開く。
2. 上のアドレスバー（フォルダの場所が表示されている欄）をクリックし、`powershell` と入力して Enter。
   → そのフォルダを「今いる場所」にした状態で PowerShell が開きます。

   （Windows 11 なら、フォルダの何もないところを右クリック →「ターミナルで開く」でも同じです）

3. 最初の行の `PS C:\Users\...\seqkit-practice>` のように、末尾が `seqkit-practice` になっていれば OK。

### 圧縮ファイルを展開する

```powershell
tar -xzf seqkit_windows_amd64.exe.tar.gz
```

| 部分 | 意味 |
| --- | --- |
| `tar` | 圧縮ファイルを扱う道具。Windows 10 (1803) 以降に最初から入っています [8] |
| `-x` | extract（取り出す） |
| `-z` | gzip 形式（`.gz`）を解凍する |
| `-f ファイル名` | どのファイルを対象にするか |

続けて次を入力すると、フォルダの中身が一覧表示されます。`seqkit.exe` ができていれば成功です。

```powershell
dir
```

（`dir` = directory。今いるフォルダのファイル一覧を表示する命令です）

---

## ステップ C-2: seqkit を動かす

### ① バージョンを表示する（動作確認）

```powershell
.\seqkit.exe version
```

- `.\` は「**今いるフォルダの中の**」という意味です。PowerShell は安全のため、今いるフォルダのプログラムを名前だけでは実行しない決まりになっているので、`.\` を付けます [9]。
- `seqkit v2.14.0` のように表示されれば成功です。

### ② ファイルの統計を見る（`stats`）

```powershell
.\seqkit.exe stats hairpin.fa.gz Illimina1.8.fq.gz
```

ファイル名をスペース区切りで並べると、まとめて集計します。公式ドキュメント [10] の例では次のような結果になります（版によって表示が少し違うことがあります）。

```
file               format  type  num_seqs    sum_len  min_len  avg_len  max_len
hairpin.fa.gz      FASTA   RNA     28,645  2,949,871       39      103    2,354
Illimina1.8.fq.gz  FASTQ   DNA     10,000  1,500,000      150      150      150
```

| 列 | 意味 |
| --- | --- |
| `format` | FASTA か FASTQ か（自動判定） |
| `type` | DNA / RNA / Protein（配列の文字から自動判定。hairpin は U を含むので RNA） |
| `num_seqs` | 配列の本数 |
| `sum_len` / `min_len` / `avg_len` / `max_len` | 長さの合計・最小・平均・最大（塩基数） |

### ③ もっと詳しい統計（`-a` = all）

```powershell
.\seqkit.exe stats -a Illimina1.8.fq.gz
```

ドキュメント [10] の例では `Q20(%)` = 96.16、`Q30(%)` = 89.71、`GC(%)` = 49.91 などが表示されます。

- **Q20 / Q30**: 塩基の読み間違い確率が 1/100 以下（Q20）、1/1000 以下（Q30）の塩基の割合。シーケンスデータの品質の目安です。
- **GC(%)**: G と C の割合。生物種ごとにおおよそ決まった値になります。

### ④ 先頭の 3 本だけ見る（`head`）

```powershell
.\seqkit.exe head -n 3 hairpin.fa.gz
```

`-n 3` は「3 本」。`>cel-let-7 MI0000001 Caenorhabditis elegans let-7 stem-loop` のような行が見えます。
`>` で始まる行が配列の名前、その下が配列です（FASTA 形式）。`cel` は線虫 *C. elegans* を表します。

### ⑤ ヒトの配列だけを取り出してファイルに保存する（`grep`）

```powershell
.\seqkit.exe grep -r -p "^hsa" hairpin.fa.gz -o hsa.fa
```

| 部分 | 意味 |
| --- | --- |
| `grep` | 条件に合う配列を探して取り出すサブコマンド |
| `-r` | パターンを「正規表現」として扱う |
| `-p "^hsa"` | パターン。`^` は「先頭が」という意味で、名前が `hsa`（*Homo sapiens*）で始まるもの |
| `-o hsa.fa` | 結果を `hsa.fa` というファイルに保存（output） |

保存できたら統計を取ります。

```powershell
.\seqkit.exe stats hsa.fa
```

私（Claude）がこのデータを別の方法で数えた結果では、**1,881 本**、長さは最小 41・平均約 81.9・最大 180 塩基になるはずです。同じ数字になるか確かめてみてください。

### ⑥ let-7 ファミリーを配列で探す（`grep -s`）

let-7 は線虫で発生のタイミングを制御する遺伝子として見つかった microRNA で [11]、その配列はヒトを含む多くの動物で保存されています [12]。
成熟 let-7 の 5' 側の配列 `UGAGGUAGUAG` を含むものを探します。

```powershell
.\seqkit.exe grep -s -p UGAGGUAGUAG hsa.fa -o let7.fa
.\seqkit.exe seq -n -i let7.fa
```

| 部分 | 意味 |
| --- | --- |
| `-s` | 名前ではなく**配列の中身**を検索する（両方の鎖を検索） |
| `seq -n -i` | 配列は出さず、名前（`-n`）の ID 部分（`-i`）だけ表示 |

期待される結果（私が別の方法で確認した値）は **10 本**です。

```
hsa-let-7a-1
hsa-let-7a-2
hsa-let-7a-3
hsa-let-7b
hsa-let-7c
hsa-let-7f-1
hsa-let-7f-2
hsa-let-7g
hsa-let-7i
hsa-mir-4500
```

### ⑦ モチーフの位置を調べる（`locate`）

```powershell
.\seqkit.exe locate -p UGAGGUAGUAG let7.fa
```

`strand`（どちらの鎖か）、`start`・`end`（何塩基目から何塩基目か）が表で出ます。
let-7 ファミリーでは開始位置が 4〜11 塩基目と**ヘアピンの 5' 側**にある一方、`hsa-mir-4500` だけは 54 塩基目（全長 76 塩基の 3' 側）に現れるはずです。

### ⑧ 1 塩基の違いまで許して探す（`-m 1`）

```powershell
.\seqkit.exe grep -s -m 1 -p UGAGGUAGUAG hsa.fa -o let7_mm1.fa
.\seqkit.exe seq -n -i let7_mm1.fa
```

`-m 1` は「ミスマッチ（違う塩基）を 1 つまで許す」という意味です。
私の確認では **17 本**に増え、⑥ では出てこなかった `hsa-let-7d`、`hsa-let-7e`、`hsa-mir-98` などが加わります。

---

## 考察

1. **完全一致では let-7 ファミリーの一部を見落とす。** ⑥ で `hsa-let-7d` と `hsa-let-7e` が出なかったのは、検索した 11 塩基の中に 1 塩基違いがあるためと考えられます（⑧ の 1 ミスマッチ許容で検出されたことがその裏付けです）。「ファミリー」は完全に同じ配列ではなく、よく似た配列の集まりであることが、手を動かすと実感できます。
2. **ミスマッチを許すと、関係の薄い配列も拾う可能性がある。** ⑧ で増えた中には `hsa-mir-1827` や `hsa-mir-6134` など let-7 ファミリーではないものも含まれます。11 塩基程度の短い配列で 1 塩基違いを許すと、偶然似ているだけの配列も入ってきます。検索条件をゆるめるほど**見落とし（偽陰性）は減るが、誤検出（偽陽性）は増える**、というトレードオフです。
3. **`hsa-mir-4500` は位置が違う。** let-7 のモチーフがヘアピンの 5' 側にあるのに対し、mir-4500 では 3' 側にありました。同じ配列を含んでいても、前駆体の中での位置が違えば生合成のされ方（どちらの腕が成熟 miRNA になるか）が異なる可能性があります。ここは推測なので、確かめるには miRBase の該当エントリや文献を確認する必要があります。
4. **研究室の作業との接点。** 今回の `stats`（本数・長さ・Q30・GC）は、シーケンスデータを受け取ったときに最初に確認する項目と同じです。例えば細菌のゲノム配列を NCBI からダウンロードして `stats -a` をかければ、全長と GC 含量がすぐ分かります（例: 大腸菌 K-12 MG1655 のゲノムは約 4.6 Mb [13]）。GW の準備で扱う菌のゲノムを調べるときにも使えます。

---

## つまずいたとき

| 症状 | 原因と対処 |
| --- | --- |
| `seqkit.exe : 用語 'seqkit.exe' は ... 認識されません` | `.\` を付け忘れています。`.\seqkit.exe` と入力してください [9]。 |
| `tar` で「ファイルが見つかりません」 | 今いるフォルダが違うか、ファイル名が違います。`dir` で一覧を確認し、名前をコピーして使ってください。 |
| `hairpin.fa.gz` が見つからないというエラー | ステップ B-4 のコピーを忘れています。`dir` で確認してください。 |
| `>` で結果をファイルに保存したら中身がおかしい | Windows PowerShell 5.1 では `>` で保存すると文字コードが UTF-16 になることがあります。この手順では代わりに seqkit の `-o` オプションで保存しています。 |
| 困ったことが解決しない | SeqKit の Issues（https://github.com/shenwei356/seqkit/issues）で同じ症状を検索してみましょう。それが「公開リポジトリを使う」ことの一部です。 |

---

## 次にやってみたいこと

- ブラウザだけで試せる公式チュートリアル: https://sandbox.bio/tutorials/seqkit-intro（README 冒頭で紹介されています）
- 自分の研究対象の菌のゲノムを NCBI から FASTA でダウンロードして `stats -a` をかけてみる。
- 慣れてきたら、SeqKit の Issues を読んで「ほかの人がどんな使い方をしているか」を見てみる。

---

## 参考文献

1. Shen W, Sipos B, Zhao L. SeqKit2: A Swiss Army Knife for Sequence and Alignment Processing. *iMeta*. 2024;3:e191. https://doi.org/10.1002/imt2.191
6. GitHub Docs. Cloning a repository from GitHub to GitHub Desktop. https://docs.github.com/en/desktop/adding-and-cloning-repositories/cloning-a-repository-from-github-to-github-desktop
7. Kozomara A, Griffiths-Jones S. miRBase: annotating high confidence microRNAs using deep sequencing data. *Nucleic Acids Res*. 2014;42(D1):D68–D73. https://doi.org/10.1093/nar/gkt1181 （PMID: 24275495）
8. Microsoft Command Line Blog. Tar and Curl Come to Windows! (2017-12-19). https://devblogs.microsoft.com/commandline/tar-and-curl-come-to-windows/
9. Microsoft Learn. about_Command_Precedence（PowerShell）. https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_command_precedence
10. SeqKit 公式ドキュメント Usage – stats. https://bioinf.shenwei.me/seqkit/usage/#stats
11. Reinhart BJ, Slack FJ, Basson M, et al. The 21-nucleotide let-7 RNA regulates developmental timing in *Caenorhabditis elegans*. *Nature*. 2000;403:901–906. https://doi.org/10.1038/35002607
12. Pasquinelli AE, Reinhart BJ, Slack F, et al. Conservation of the sequence and temporal expression of let-7 heterochronic regulatory RNA. *Nature*. 2000;408:86–89. https://doi.org/10.1038/35040556 （PMID: 11081512）
13. Blattner FR, Plunkett G 3rd, Bloch CA, et al. The complete genome sequence of *Escherichia coli* K-12. *Science*. 1997;277(5331):1453–1462. https://doi.org/10.1126/science.277.5331.1453

（番号 2〜5 は [01 の読み方ガイド](./01-genomics-public-repos.md) の文献です。番号は 2 つの文書で共通にしています）

### 確認についての注記
- ⑤〜⑧ の「期待される結果」は、Claude がクラウド環境で `tests/hairpin.fa.gz` を Python で直接数えて求めた値です。seqkit.exe 自体をこの手順どおりに Windows で実行して確かめたわけではないので、結果が違ったら教えてください。
- ② ③ の結果例は SeqKit 公式ドキュメント [10] に掲載されている出力です。
