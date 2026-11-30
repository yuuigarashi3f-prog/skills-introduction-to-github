# 定番の開発環境を使う: Visual Studio Code で「書く・記録する・実行する」を 1 つの画面にまとめる

作成: 2026-11-29 / 対象: 五十嵐 雄 / 所要時間の目安: 1〜2 時間 / 前提: [02](./02-seqkit-handson.md)〜[04](./04-pandoc-handson.md) を一度やったことがある

01〜04 では、目的ごとに別々の道具を使ってきました。

| やりたいこと | これまで使った道具 |
| --- | --- |
| Markdown を書く・読む | メモ帳、GitHub の Web 画面 |
| 変更を記録して GitHub に送る | GitHub Desktop |
| コマンドを打つ（SeqKit、pandoc） | PowerShell（エクスプローラーのアドレス欄から開く） |

今回は、これらを**1 つの画面にまとめる道具**を使います。題材は **Visual Studio Code（ビジュアル スタジオ コード、略して VS Code）** です。
SeqKit や pandoc のような「1 つの仕事をする道具」ではなく、**いろいろな道具を使うための作業場**です。

---

## なぜ VS Code を選んだか

| 観点 | VS Code |
| --- | --- |
| 何をする道具か | 文字のファイル（Markdown、Python や R のコードなど）を編集する「エディタ」。README では「コードエディタの手軽さに、開発者が必要とする『編集・実行・デバッグ』の機能を合わせたもの」と説明されています [1] |
| 「皆が扱っている」か | Stack Overflow の 2025 年の開発者調査では、回答者 26,143 人のうち **75.9%** が「この 1 年よく使った」と答え、**5 年連続で最も使われている開発環境**でした [2]。2 位の Visual Studio（29.0%）を大きく引き離しています |
| 研究生活での使いどころ | GM の資料や JS のメモを Markdown で書く、解析コード（将来の Python・R）を書いて実行する、それを Git で記録する、を全部 1 つの画面でできる |
| Windows で動くか | 動きます。ただし **Windows 10 には注意点**があります（ステップ A） |
| これまでの復習になるか | なります。Git（02〜04 で GitHub Desktop が裏でやっていたこと）、PowerShell のコマンド（03 の 9 節）、pandoc（04）を、VS Code の中から使います |

ほかにも conda、Docker、Python + pandas を候補として考えました。Docker も同じ調査で 71.1% と広く使われていますが [2]、Windows 10 では WSL2 という仕組みを先に整える必要があり、初回の 1〜2 時間で「できた」と感じるまでの距離が長いと判断しました。
Python や conda は、VS Code を入れておくと**その上で始められる**ので、今回の次の一歩にします（「次に試すならこれ」の節）。

リポジトリ: https://github.com/microsoft/vscode

---

## GitHub の上での VS Code を読む（01 の復習）

microsoft/vscode の README を読むと、面白いことが書いてあります [1]。

- このリポジトリの名前は **「Code - OSS」** で、中身のソースコードは **MIT ライセンス**（誰でも自由に使ってよい、という条件）で公開されている。
- 私たちがダウンロードして使う **「Visual Studio Code」は、Code - OSS に Microsoft 独自の調整を加えて配布しているもの**で、こちらは Microsoft の製品ライセンスで配られている。

つまり、**「公開されているソースコード」と「配られている完成品」が別のもの**です。
実際に Releases を開くと、最新版 1.148.0（2026-11-24）の Assets には **`Source code (zip)` と `Source code (tar.gz)` の 2 つしかありません**（Claude が確認）[3]。
SeqKit や pandoc のように、Releases から `.exe` や `.zip` を拾ってくる場所ではないのです。

> 04 で紹介した FFmpeg も「公式はソースコードだけ、実行ファイルは別の場所」でした。VS Code はそれに近いですが、**完成品の配布元も公式（Microsoft の公式サイト）**である点が違います。

ほかにも、このリポジトリには 03 の「型」を学んだ目で見ると分かることがあります。

| 場所 | 何があるか |
| --- | --- |
| Issues | 世界中の利用者からの不具合報告・要望（README の上のバッジで件数が見えます [1]） |
| `CONTRIBUTING.md` | 不具合の報告のしかた、開発に参加するしかた |
| 別リポジトリ `microsoft/vscode-docs` | **公式ドキュメント（説明書）の原稿**。この教材の出典の多くは、ここの Markdown を直接読んで確かめました [4] |

説明書そのものが GitHub で Markdown として管理され、誰でもプルリクエストで直せるようになっている、というのも覚えておくとよいと思います。

---

## この手順でやること（全体像）

```
(A) 準備: Windows 10 での注意点を知る
 │
(B) VS Code を公式インストーラで入れる ← 03 の「型」と違う
 │
(C) Git for Windows を Releases から入れる ← 03 の「型」そのもの（ハッシュ値の確認も）
 │
(D) 日本語化して、skills-introduction-to-github フォルダを開く
 │
(E) 教材 01〜04 を Markdown プレビューで読む・リポジトリ全体を検索する
 │
(F) Git: ブランチを作る → 編集する → 色付きの印を見る → コミット → プッシュ（GitHub Desktop を使わない）
 │
(G) 統合ターミナルから pandoc を動かす（PowerShell を別の窓で開かない）
 │
(H) 拡張機能で、自分用に道具を足す
```

---

## ステップ A: 準備（Windows 10 での注意点）

### Windows 10 は「公式のサポート対象」から外れています

VS Code の動作環境には「**サポートされている版の Windows（64 ビット）**」と書かれています [5]。
そして Microsoft の一覧によると、**Windows 10 の最終版 22H2 は 2025-10-14 に更新が終了**しており、2026-11-29 時点の「サポートされている版」の一覧の Home・Pro の欄は「End of updates（更新終了）」になっています [6]。

まとめると、

- **公式には**、Windows 10 の PC で VS Code を使うことは「サポート対象外」です。
- ただし、VS Code の FAQ で「この版から動かなくなる」と明記されているのは Windows 7・8・8.1 だけで、**Windows 10 で動かなくなるという告知は、2026-11-27 時点の公式ドキュメントには見当たりませんでした** [7]。
- 端末（ターミナル）の機能については「Windows 10 の 1809（2018 年秋）より前の版では動かない」という注意があります [8]。22H2 はそれより新しいので問題ありません。

なので、**今は Windows 10 でもおそらく問題なく動く**と考えますが、**Claude は Windows 10 の実機で確かめていません**。
もしインストールや起動で止まったら、そのときの画面の文字を教えてください。

> 考察（教材の本題からは外れますが大事なこと）: Windows 10 そのものに安全のための更新が来なくなっている、ということでもあります。研究室のデータを扱う PC なら、Windows 11 への移行を研究室の先生や情報担当の人に相談しておくとよいと思います。

### 自分の PC が 64 ビットか確かめる（03 の 3 節と同じ）

**設定 → システム → バージョン情報** の「システムの種類」が `64 ビット オペレーティング システム、x64 ベース プロセッサ` なら、以下の手順どおりで大丈夫です。

---

## ステップ B: VS Code を公式インストーラで入れる（03 の「型」と違う点）

### 03 の「型」とどこが違うか

| | 03 の型（SeqKit・pandoc） | VS Code |
| --- | --- | --- |
| どこから入手するか | GitHub の **Releases** | **公式サイト**（Releases にはソースコードしかない [3]） |
| 何を入手するか | `.exe` 1 個、または `.zip` | **インストーラ**（`VSCodeUserSetup-バージョン.exe`）[9] |
| どこに置くか | 自分で作った作業フォルダ | インストーラが自動で決める（`C:\Users\yuu\AppData\Local\Programs\Microsoft VS Code`）[9] |
| 動かし方 | `.\seqkit.exe` のように場所を付けて打つ | スタートメニューから起動。PowerShell では `code` と打つだけ（`Path` に登録されるため）[9] |
| 更新 | 新しい版を自分で取りに行く | **自動で更新される**（毎週新しい版が出ます）[9] |

04 で pandoc の `.msi`（インストーラ）を「毎日使うと決めた人向け」と書きました。VS Code は**毎日使う作業場**なので、インストーラで入れるのが自然です。

### User setup と System setup

公式には 2 種類のインストーラがあります [9]。

| 種類 | 対象 | 管理者の権限 | おすすめ |
| --- | --- | --- | --- |
| **User setup** | 自分の Windows アカウントだけ | **いらない** | **これを選ぶ**（公式も「ほとんどの人に推奨」と書いています [9]） |
| System setup | その PC のすべての利用者 | 必要 | 研究室の共用 PC に入れるとき |

### 手順

1. ブラウザで https://code.visualstudio.com/download を開く。
2. **Windows** の大きなボタン（または `User Installer` の `x64`）を押してダウンロードする。ファイル名は `VSCodeUserSetup-x64-1.148.x.exe` のような形になるはずです。
   - ここでも `x64` が CPU の名前です（03 の表、04 の考察を参照）。
3. ダウンロードした `.exe` をダブルクリックして、画面の指示に沿って進める。
   - 「使用許諾契約書」は内容を読んでから同意してください。
   - **「追加タスクの選択」**の画面では、次の 2 つにチェックが入っていることを確認します。
     - **PATH への追加**（`Add to PATH`）: PowerShell で `code` と打つだけで起動できるようになります。公式の「`code` コマンドが見つからない」の対処でも、このチェックを確認するよう書かれています [9]。
     - **エクスプローラーのファイル（ディレクトリ）コンテキストメニューに [Code で開く] アクションを追加する**: フォルダを右クリックして VS Code で開けるようになります。便利なので入れておくのがおすすめです（画面の文言は版によって少し違うかもしれません）。
   - 途中に **GitHub Copilot CLI** の画面が出ることがあります [9]。これは別の製品（有料のサブスクリプションが必要）なので、よく分からなければ **「Don't add the copilot command（追加しない）」** を選んでかまいません。
4. 最後に「Visual Studio Code を実行する」にチェックを入れて完了します。

---

## ステップ C: Git for Windows を入れる（03 の「型」そのもの）

### なぜ別に Git を入れるのか

ここが一番の落とし穴です。**GitHub Desktop を入れていても、VS Code の Git 機能は使えません。**

- VS Code には Git を操作する画面が最初から入っていますが、**Git そのものは別に入れる必要がある**と公式に書かれています [10]。
- そして VS Code の FAQ には「GitHub Desktop を Git の操作に使えるか？」という質問に対して、**「いいえ。GitHub Desktop を入れても、Git を別に入れる必要があることに変わりはない」**と明記されています [11]。

GitHub Desktop は、自分専用の Git を中に抱えていて、それを外の道具には貸してくれない、というイメージです。

### まず、もう入っていないか確かめる

PowerShell（03 の 4 節の方法でどこから開いても OK）で次を打ちます。

```powershell
git --version
```

- `git version 2.xx.x.windows.1` のように表示されたら、**すでに入っています**。この節は飛ばしてステップ D へ。
- `git : 用語 'git' は、コマンドレット、関数、スクリプト ファイル、または操作可能なプログラムの名前として認識されません。` のように出たら、入っていません。以下に進みます。

### Releases から版を選ぶ（03・04 の復習）

Git の公式サイト（git-scm.com）の Windows 用ダウンロードは、**GitHub の `git-for-windows/git` の Releases** に置かれた同じファイルを指しています [12][13]。せっかくなので Releases から取ってきて、04 で覚えたハッシュ値の確認もやってみましょう。

1. https://github.com/git-for-windows/git/releases を開く。
2. 最新版（2026-11-29 時点では **Git for Windows 2.56.1**、2026-11-10 公開）を開く。

Assets はなんと 99 個あります [13]。でも 03 の読み方で絞り込めます。主なものを抜き出すと次のとおりです。

| ファイル名 | 何か | 選ぶ？ |
| --- | --- | --- |
| **`Git-2.56.1-64-bit.exe`** | **Windows・x64 用のインストーラ**（63.8 MB） | **これを選ぶ** |
| `Git-2.56.1-arm64.exe` | ARM の Windows PC 用インストーラ | × |
| `PortableGit-2.56.1-64-bit.7z.exe` | インストールしないで使う版（USB メモリに入れて持ち歩く用） | × |
| `MinGit-2.56.1-64-bit.zip` | 他のアプリに組み込むための最小限の版 | × |
| `Git-2.56.1-mingw64.exe` | 開発者向けの別の作り方をした版 | × |
| `mingw-w64-....pkg.tar.xz` など大量のファイル | 部品ごとのパッケージ（上級者向け） | × |

ここから読み取れること:

1. **今回は `64-bit` が「x64」の意味です。** SeqKit の `amd64`、pandoc の `x86_64`、FFmpeg の `win64` に続いて、**5 つ目の呼び方**です。
2. **`Git-` で始まり `.exe` で終わる、`64-bit` のもの**、と「何の道具か・どの CPU 用か・どんな形式か」の 3 つで絞り込めば、99 個あっても迷いません。
3. git-scm.com のページでは「**Git for Windows/x64 Setup**」と書かれているものが、このファイルです [12]。

3. **`Git-2.56.1-64-bit.exe`** をダウンロードする。

### ハッシュ値を確かめる（04 のステップ B の復習）

ダウンロードしたフォルダ（たいていは `ダウンロード`）で PowerShell を開き、次を打ちます。

```powershell
(Get-FileHash .\Git-2.56.1-64-bit.exe).Hash -eq "c330c72e10b408cc39994bfefdb63542b0d93d21699325c3e0bd874af8a5a559"
```

右側の値は、Releases の説明文の表と Assets の欄に載っている SHA-256 の値です（2 か所の値が一致していることを Claude が確認しました）[13]。
`True` なら OK、`False` ならダウンロードし直してください。

### インストールする

1. `Git-2.56.1-64-bit.exe` をダブルクリック。
2. たくさんの設定画面が出てきますが、**基本はすべて最初から選ばれているもの（既定値）のまま「Next」で進めて大丈夫です。**
3. 1 つだけ変えるとよいのが、**「Choosing the default editor used by Git（Git が使う既定のエディタの選択）」** の画面です。
   - 最初は `Vim` という、操作に慣れが必要なエディタが選ばれています。
   - 一覧から **`Use Visual Studio Code as Git's default editor`** を選んでおくと、Git が文章の入力を求めてきたときに VS Code が開くようになります。
   - ステップ B で VS Code を先に入れたのは、このためです（VS Code が入っていないと、この選択肢は選べません）。
4. 最後に「Install」→「Finish」。

> Claude の確認: インストーラの画面の構成は、Claude は実機で確かめていません。版によって画面の順番や文言が変わることがあります。迷ったら既定値のままで進めてください。後から VS Code 側で困ることはほとんどありません。

### 動作確認

**PowerShell をいったん閉じて、開き直してから**（インストール前に開いた窓は、新しく登録された `Path` を知らないため [9]）:

```powershell
git --version
```

`git version 2.56.1.windows.1` と表示されれば成功です。

### 「自分の名前とメール」が設定されているか確かめる

コミット（変更の記録）には、**誰が記録したか**（名前とメールアドレス）が書き込まれます。GitHub Desktop の最初の設定で入力した値が、すでに Git 全体の設定に入っていることが多いので、まず確認します。

```powershell
git config --global user.name
git config --global user.email
```

| 部分 | 意味 |
| --- | --- |
| `git config` | Git の設定を見る・変える |
| `--global` | 「この PC の自分のアカウント全体の設定」を対象にする（リポジトリごとではなく） |
| `user.name` / `user.email` | 見たい設定の名前 |

- 名前とメールが表示されたら、そのままで OK です。
- 何も表示されなかったら、次のように設定します（`"..."` の中は自分のものに置き換えてください）[14]。

```powershell
git config --global user.name "Yu Igarashi"
git config --global user.email "GitHub に登録したメールアドレス"
```

> メールアドレスは、公開リポジトリに push すると**誰でも見られる状態で記録されます** [14]。気になる場合は、GitHub の **Settings → Emails** に表示される `数字+ユーザー名@users.noreply.github.com` という「表に出ない用」のアドレスを使えます [15]。GitHub Desktop の設定（File → Options → Git）に入っているものと同じにしておくと、どちらで記録しても同じ人として扱われます。

---

## ステップ D: 日本語化して、リポジトリのフォルダを開く

### ① 日本語化する（初めての拡張機能）

VS Code は最初は英語で表示されます。Windows が日本語の場合、起動すると右下に「**日本語の言語パックをインストールして、表示言語を日本語に変更しますか？**」のような通知が出ます [16]。

1. 通知の **「Install and Restart（インストールして再起動）」** を押す。
2. VS Code が再起動して、メニューが日本語になります。

通知が出なかったとき・消してしまったときは:

1. **Ctrl + Shift + P** を押す（**コマンドパレット**。VS Code のあらゆる機能を名前で呼び出せる入力欄です。以後もよく使います）。
2. `display` と打つと **「Configure Display Language」** が出るので選ぶ [16]。
3. 一覧から **日本語 (ja)** を選び、再起動する。

このとき入ったのは **「Japanese Language Pack for Visual Studio Code」**（発行元 `MS-CEINTL`、つまり Microsoft）という**拡張機能**です。翻訳そのものも GitHub の `microsoft/vscode-loc` リポジトリで公開されています [17]。拡張機能については ステップ H でもう一度扱います。

### ② リポジトリのフォルダを開く

1. メニューの **ファイル → フォルダーを開く...** を選ぶ。
2. `C:\Users\yuu\Documents\GitHub\skills-introduction-to-github` を選んで「フォルダーの選択」。
   - 場所が分からないときは、GitHub Desktop の **Repository → Show in Explorer** で開いたフォルダです。
3. **「このフォルダー内のファイルの作成者を信頼しますか？」** と聞かれます。
   - これは**ワークスペースの信頼**という安全のための仕組みで、知らない人が作ったフォルダの中の設定やコードが勝手に動かないようにするためのものです [18]。
   - **このリポジトリは自分のもの**なので「**はい、作成者を信頼します**」を選びます。
   - 逆に、知らない人のリポジトリをクローンして開くときは、中身を確かめるまで「いいえ」（制限モード）にしておくのが安全です [18]。

> エクスプローラーでフォルダを右クリック → **「Code で開く」** でも同じことができます（ステップ B でチェックを入れた場合）。

### ③ 画面の見方

| 場所 | 何があるか |
| --- | --- |
| 一番左の縦のアイコン列（**アクティビティ バー**） | 上から **エクスプローラー**（ファイルの一覧）、**検索**、**ソース管理**（Git）、実行とデバッグ、**拡張機能** |
| その右（**サイドバー**） | 選んだアイコンの中身。最初はファイルの一覧（`public-repos`、`PROFILE.md`、`README.md` など） |
| 真ん中（**エディタ**） | ファイルの中身を表示・編集する場所 |
| 一番下の細い帯（**ステータス バー**） | 左下に **`main`** と表示されていれば、VS Code がこのフォルダを Git のリポジトリだと認識しています |

左下に `main` が出ていなければ、ステップ C の Git が見つかっていません（「つまずいたとき」を参照）。

### ④ 最新の状態を取り込む（GitHub Desktop の Fetch・Pull にあたる）

この教材（05）をマージした直後なら、手元のフォルダにはまだ 05 が入っていません。

1. 左の **ソース管理** アイコン（枝分かれした線の形。**Ctrl + Shift + G**）を押す。
2. 上の **「…」（その他の操作）→ プル** を選ぶ [19]。
3. エクスプローラーに `public-repos/05-vscode-handson.md` が現れれば成功です。

> GitHub Desktop の「Fetch origin」は「GitHub に新しい変更があるか見に行く」、「Pull origin」は「それを手元に取り込む」でした。VS Code では **フェッチ**（見に行くだけ）と **プル**（取り込む）が同じ意味で使われています [19]。

---

## ステップ E: 教材を Markdown プレビューで読む・リポジトリ全体を検索する

### ① プレビュー（メモ帳との一番の違い）

1. エクスプローラーで `public-repos` → `README.md` をクリックして開く。
2. **Ctrl + Shift + V** を押す → 見出し・表・リンクが、GitHub で見たときのような見た目で表示されます（**プレビュー**）[20]。
3. もう一度 `README.md` のタブを開き、今度は **Ctrl + K を押して離してから V** を押す → **左に Markdown の文字、右にプレビュー**が並びます [20]。
4. 左側で文字を書き換えると、**右側のプレビューがその場で変わります**。（試したら **Ctrl + Z** で元に戻してください）
5. プレビューの中の `01-genomics-public-repos.md` などのリンクを押すと、その教材に移動できます。01〜04 をこの画面で読み直してみてください。

メモ帳では「`|` や `#` が並んだ文字」でしか見えなかったものが、書きながら完成形を確認できるようになります。

### ② プレビューと pandoc の「方言」の違いに気づく

`public-repos/samples/04-progress-report.md` を開いてプレビューしてみてください。

- 先頭の `---` で囲まれたメタデータ（タイトル・著者・日付）は、プレビューでは隠れます。
- 一方、`OD~600~`（下付き文字）や `[^1]`（脚注）は、**記号のまま表示される**はずです。

これは、VS Code のプレビューが使っている Markdown の読み取り部品（`markdown-it`）に、pandoc 独自の書き方（下付き文字・脚注）を読む機能が入っていないためです（VS Code のソースコードの `extensions/markdown-language-features/package.json` で、組み込まれている部品を確認しました [21]）。
**Markdown には「方言」がある**ので、「VS Code のプレビューで崩れて見えても、pandoc で Word にすれば正しく出る」ことがあります。最終的な見た目は 04 の pandoc で確かめる、と覚えておけば十分です。

### ③ リポジトリ全体を検索する（Ctrl + Shift + F）

1. 左の **検索** アイコン（虫眼鏡。**Ctrl + Shift + F**）を押す。
2. 入力欄に `let-7` と打つ。
3. 01〜04 のどこに `let-7` が出てくるかが、ファイルごとに一覧で表示されます。行をクリックすると、その場所が開きます。

> 実はこの検索の中身は、**04 の「次に試すならこれ」で紹介した ripgrep** です。VS Code のソースコードの `package.json` に、部品として `@vscode/ripgrep-universal` が書かれています（Claude が確認）[22]。
> 04 で「Releases から取ってきて試せる」と紹介した道具が、世界で一番使われているエディタの中で毎日動いている、ということです。

---

## ステップ F: VS Code だけで Git を使う（GitHub Desktop を経由しない）

ここからは、**GitHub Desktop を一度も開かずに**、ブランチを作る → 編集 → コミット → プッシュ → プルリクエスト、までやります。GitHub の入門コース（Introduction to GitHub）でやった流れを、別の道具でもう一度なぞる形です。

### ① ブランチを作る

1. 左下のステータス バーの **`main`** をクリックする [23]。
2. 画面の上に一覧が出るので、**「+ 新しいブランチの作成...」** を選ぶ（**Git: Create Branch...** という名前でも出てきます）[23]。
3. 名前に `vscode-practice` と打って Enter。
4. 左下の表示が **`vscode-practice`** に変われば成功です。

### ② 練習用のファイルを作る（1 回目のコミットまで）

1. エクスプローラーで `public-repos/samples/04-progress-report.md` を右クリック → **コピー**。
2. `samples` フォルダを右クリック → **貼り付け**。`04-progress-report copy.md` のような名前でコピーができます。
3. それを右クリック → **名前の変更**（または **F2**）で `05-my-report.md` にする。
4. 左の **ソース管理** を見ると、「変更」の下に `05-my-report.md` があり、右端に **`U`** と表示されています。
   - **`U` = Untracked（追跡されていない）**: Git がまだ一度も記録したことのない、新しいファイルという意味です [24]。

コミットします。

5. ソース管理の上の入力欄（「メッセージ」）に `Add my practice report` と打つ。
6. **「✓ コミット」** ボタンを押す。
7. 「**ステージされている変更がありません。すべての変更をステージしてコミットしますか？**」のような確認が出たら **「はい」** を選ぶ。

> **ステージ**とは、「次のコミットに含める変更を選んで、待合室に入れておく」ことです [24]。GitHub Desktop では、Changes の一覧の**チェックボックス**がこれにあたっていました。VS Code では、ファイルの右の **`+`** を押すと 1 つずつステージできます。今回のように全部まとめてコミットするなら、確認に「はい」と答えるだけで大丈夫です。

### ③ 編集して、左の「色付きの印」を見る（Git との統合）

ここが今回いちばん見てほしいところです。`05-my-report.md` を開いて、次の 3 つの編集をします。

1. **書き換える**: 3 行目の `author: 五十嵐 雄` はそのままにして、4 行目の日付 `date: 2026-11-29` を今日の日付に書き換える。
2. **書き足す**: 「考察と次の予定」の 2 つの箇条書きの下に、新しい行 `- VS Code で編集した。` を書き足す。
3. **消す**: 「次回は定常期まで測定を延ばす。」の行を丸ごと消す（行にカーソルを置いて **Ctrl + Shift + K** で 1 行削除できます）。
4. **Ctrl + S** で保存する。

すると、エディタの行番号の右に**色付きの印**が付きます [25]。

| 印 | 意味 |
| --- | --- |
| **青い縦線** | 書き換えた行（手順 1） |
| **緑の縦線** | 新しく書き足した行（手順 2） |
| **赤い三角** | ここにあった行を消した（手順 3） |

これは、VS Code が**直前のコミット（②で記録した状態）と、今のファイルを比べて**、違うところに印を付けているのです。②でコミットしておかなかったら、ファイル全体が「新しいファイル」なので、この印は出ません。

5. 青い線をクリックしてみてください。**その場で「元はどうだったか」が表示されます**（インライン差分）[25]。
6. 左の **ソース管理** で `05-my-report.md` をクリックすると、**左に前のコミット・右に今のファイル**が並んだ画面（差分エディタ）が開きます [25]。GitHub のプルリクエストの「Files changed」と同じ見え方です。
7. ファイルの右端の表示が、今度は **`M`（Modified = 変更された）** になっています。

コミットします。

8. メッセージに `Update practice report in VS Code` と打って **✓ コミット**（確認が出たら「はい」）。

### ④ プッシュする（GitHub に送る）

1. ソース管理に **「Branch の発行」**（Publish Branch）というボタンが出ています。左下のステータス バーにも雲と矢印のアイコンが出ているはずです [19]。
   - `vscode-practice` ブランチはまだ手元にしかないので、**「GitHub にもこのブランチを作って送る」**ことを「発行（publish）」と呼んでいます [19]。
2. 押すと、初回は **GitHub へのサインイン**を求められます。
   - ブラウザ、または「Git Credential Manager」という小さな窓が開くので、画面に沿って GitHub にサインインし、許可します。
   - これは Git for Windows に入っている **Git Credential Manager** という、サインイン情報を安全に覚えておく部品の働きです [11][19]。一度許可すれば、次回からは聞かれません。
   - パスワードやワンタイムコードは、**必ず自分で**、GitHub の公式の画面（`github.com`）にだけ入力してください。
3. エラーが出ずに終われば成功です。

> 2 回目以降、同じブランチでコミットを足したときは、ボタンが **「変更の同期」**（Sync Changes）になります。これは「プルしてからプッシュする」をまとめてやるボタンです。ステータス バーの `↑1` は「GitHub に送っていないコミットが 1 つ」、`↓1` は「GitHub にあって手元にないコミットが 1 つ」という意味です [19]。

### ⑤ プルリクエストを作る（GitHub の Web 画面で）

1. ブラウザで https://github.com/yuuigarashi3f-prog/skills-introduction-to-github を開く。
2. 黄色い帯で **「vscode-practice had recent pushes」** と出ているので、**Compare & pull request** を押す。
3. 入門コースでやったのと同じように、タイトルと説明を書いて **Create pull request**。
4. **Files changed** タブを開くと、③の差分エディタで見たのと同じ変更（緑の追加・赤の削除）が表示されます。
5. 問題なければ **Merge pull request** → **Confirm merge**。

### ⑥ VS Code に戻って、main を最新にする

1. 左下の `vscode-practice` をクリック → 一覧から **`main`** を選ぶ（ブランチの切り替え = **チェックアウト**）[23]。
2. ソース管理の **「…」→ プル** で、⑤のマージを手元に取り込む。

### ⑦ GitHub Desktop を開いてみる

ここで初めて GitHub Desktop を開いて、`skills-introduction-to-github` の **History** を見てください。
**VS Code でしたコミット（`Add my practice report`、`Update practice report in VS Code`）が、ちゃんと並んでいるはずです。**

VS Code も GitHub Desktop も、**同じフォルダの中の `.git` という隠しフォルダ（Git の記録帳）を読み書きしているだけ**なので、どちらで記録しても同じ記録になります。
「どちらかに乗り換えないといけない」わけではなく、**場面に合わせて使い分けられる**ということです。

---

## ステップ G: 統合ターミナルから pandoc を動かす

### ① ターミナルを開く

メニューの **表示 → ターミナル** を選びます [8]。
（キーボードなら **Ctrl + @**。英語配列のキーボードでは `Ctrl + 半角/全角の左隣のキー（`` ` ``）` ですが、日本語配列では `@` のキーになります。迷ったらメニューから開けば確実です）

画面の下半分に、見慣れた PowerShell が開きます。

```
PS C:\Users\yuu\Documents\GitHub\skills-introduction-to-github>
```

03 の 4 節で練習した「エクスプローラーのアドレス欄に `powershell` と打つ」をしなくても、**最初から今開いているフォルダが「今いる場所」になっています** [8]。

### ② Git の記録を、コマンドでも見てみる

```powershell
git log --oneline -3
```

| 部分 | 意味 |
| --- | --- |
| `git log` | コミットの記録（履歴）を表示する |
| `--oneline` | 1 つのコミットを 1 行で短く表示する |
| `-3` | 新しいほうから 3 つだけ |

ステップ F でボタンを押してしたコミットが、文字でも見えます。**VS Code のボタンは、裏でこの `git` コマンドを動かしている**のです。

### ③ pandoc で Word にする

04 で `pandoc-practice` フォルダに置いた `pandoc.exe` を、**場所を付けて**呼び出します（03 の 9 節:「今いる場所にないプログラムは、場所を付けて呼ぶ」）。

```powershell
C:\Users\yuu\Documents\pandoc-practice\pandoc.exe -f markdown+east_asian_line_breaks public-repos\samples\05-my-report.md -o C:\Users\yuu\Documents\pandoc-practice\05-my-report.docx
```

| 部分 | 意味 |
| --- | --- |
| `C:\Users\yuu\Documents\pandoc-practice\pandoc.exe` | 道具。04 の C④ で `pandoc-practice` に移した pandoc.exe（移していない場合は `...\pandoc-practice\pandoc-3.14\pandoc.exe`） |
| `-f markdown+east_asian_line_breaks` | 04 の D③ と同じ。日本語の改行に空白が入らないようにする |
| `public-repos\samples\05-my-report.md` | 材料。**今いる場所（リポジトリ）からの道のり**で書いている |
| `-o C:\...\pandoc-practice\05-my-report.docx` | 出力先。**わざとリポジトリの外**に書き出している（理由は下） |

> 長いパスを全部打つ必要はありません。`C:\Users\yuu\Documents\pan` まで打って **Tab キー**を押すと、残りを補ってくれます（何度か押すと候補が切り替わります）。

できたら開きます。

```powershell
start C:\Users\yuu\Documents\pandoc-practice\05-my-report.docx
```

ステップ F で書き足した「VS Code で編集した。」が Word にも入っていれば成功です。

**なぜリポジトリの外に出したのか**: `.docx` をリポジトリの中に作ると、ソース管理に「新しいファイル（`U`）」として出てきます。04 の考察で見たように、Word ファイルは Git で差分が見えないので、**Markdown（元の原稿）だけを Git で管理して、Word は「その都度作る出力」として外に置く**ほうが整理しやすいと考えます。

### ④ 左右に並べて作業する

ここまでで、**上にエディタ（Markdown を書く）、下にターミナル（pandoc を動かす）、左にソース管理（Git で記録する）**が 1 つの画面に並びました。
「メモ帳で書いて保存 → エクスプローラーで PowerShell を開いて変換 → GitHub Desktop でコミット」と 3 つの窓を行き来していた作業が、窓を切り替えずにできます。

---

## ステップ H: 拡張機能で、自分用に道具を足す

### 拡張機能とは

VS Code 本体は「文字を書く・Git を使う・ターミナルを開く」などの基本だけを持っていて、**特定の言語や作業のための機能は「拡張機能」として後から足す**しくみです [26]。
スマートフォンにアプリを入れるのに似ています。ステップ D で入れた日本語の言語パックも拡張機能の 1 つでした。

### 安全に選ぶためのポイント

公式ドキュメントには、**「拡張機能は VS Code 本体と同じ権限を持つ」**と書かれています [26]。つまり、悪意のある拡張機能を入れると、PC のファイルを読まれるおそれがあります。
そのため VS Code 1.97 以降は、**Microsoft 以外の発行元の拡張機能を初めて入れるとき、「この発行元を信頼しますか」と確認が出ます** [26]。

選ぶときは、03 で「公開リポジトリを選ぶとき」に見た観点がそのまま使えます。

| 見るところ | 03 での対応 |
| --- | --- |
| **発行元（publisher）**と、名前の横の青いチェック（確認済みの発行元） | 誰のリポジトリか |
| **インストール数**と評価 | スターの数 |
| 拡張機能の **ID**（`発行元.名前` の形。似た名前の偽物と区別できる [26]） | リポジトリの URL |
| 詳細ページから **GitHub のリポジトリ**に飛べるか | ソースコードが公開されているか |

### ① Markdown All in One を入れる

1. 左の **拡張機能** アイコン（四角が 4 つ並んだ形。**Ctrl + Shift + X**）を押す。
2. 検索欄に `Markdown All in One` と打つ。
3. 発行元が **`Yu Zhang`**、ID が **`yzhang.markdown-all-in-one`** のものを選ぶ（ソースコード: https://github.com/yzhang-gh/vscode-markdown ）[27]。
4. **インストール** を押す。発行元を信頼するか聞かれたら、上の表の観点で確かめてから「信頼してインストール」。

できるようになること（README より [27]）:

| 操作 | 何が起きるか |
| --- | --- |
| 文字を選んで **Ctrl + B** | 太字（`**文字**`）にする／戻す |
| **Ctrl + Shift + ]** | 見出しのレベルを上げる（`##` → `#`） |
| **Alt + C** | チェックリスト `- [ ]` の印を付ける／外す |
| コマンドパレット（Ctrl + Shift + P）→ **Markdown All in One: Create Table of Contents** | 見出しから**目次を自動で作る**（GM の資料が長くなったときに便利） |
| 表の中で **Shift + Alt + F**（ドキュメントのフォーマット） | 表の `|` の位置をそろえて読みやすくする |

`05-my-report.md` で試してみてください（試したら Ctrl + Z で戻すか、コミットせずにソース管理で「変更を破棄」してもかまいません）。

### ② これから入れると便利なもの（今は入れなくてよい）

| 拡張機能（ID） | いつ入れるか |
| --- | --- |
| Python（`ms-python.python`）[28] | Python で解析を始めるとき |
| Jupyter（`ms-toolsai.jupyter`）[28] | Python のノートブック（`.ipynb`）を VS Code で開きたいとき |
| R（`REditorSupport.r`）[29] | R でグラフ（01 の ggplot2）を作り始めるとき |
| WSL（`ms-vscode-remote.remote-wsl`）[9] | 03 で紹介した WSL（Windows の中の Linux）を入れたとき。Windows の VS Code から、Linux の中のファイルやコマンドを直接扱えます |

**必要になったときに 1 つずつ入れる**のがおすすめです。入れすぎると起動が遅くなり、どの拡張機能が何をしているか分からなくなります。

---

## つまずいたとき

| 症状 | 原因と対処 |
| --- | --- |
| 左下に `main` が出ない／ソース管理に「Git が見つかりません」のような表示 | Git for Windows が入っていないか、入れた後に VS Code を再起動していません。**VS Code を一度閉じて開き直して**ください [30]。それでもだめなら、統合ターミナルで `git --version` を打って、ステップ C の確認からやり直してください |
| ソース管理に「リポジトリを初期化する」ボタンが出る | 開いたフォルダが違います（Git の記録帳 `.git` があるのは `skills-introduction-to-github` の中です）。**ファイル → フォルダーを開く** で、リポジトリのフォルダそのものを開き直してください。**ここでボタンを押してはいけません**（新しい空の記録帳ができてしまいます） |
| ソース管理に「安全でないリポジトリ」と表示される | フォルダの持ち主が今の Windows アカウントと違う、と Git が判断したときに出ます。場所が自分のリポジトリで間違いないことを確かめてから「安全でないリポジトリの管理」で許可してください [30] |
| `code : 用語 'code' は ... 認識されません` | PowerShell をインストール前から開いたままです。開き直してください。それでもだめなら、インストーラをもう一度実行して `Add to PATH` にチェックが入っているか確認します [9] |
| コミットしようとすると「ユーザー名とメールを設定してください」と言われる | ステップ C の最後の `git config --global user.name` / `user.email` を設定してください [14] |
| プッシュでサインインの画面が出ない・失敗する | ブラウザのポップアップがブロックされていないか確認してください。GitHub Desktop で同じリポジトリが Push できるなら、リポジトリ自体には問題ありません |
| ブランチを切り替えようとしたら止められた | 保存していない、またはコミットしていない変更があります。先にコミットするか、変更を破棄してから切り替えてください [23] |
| `Ctrl + @` でターミナルが開かない | メニューの **表示 → ターミナル** から開いてください。キーの割り当ては **ファイル → ユーザー設定 → キーボード ショートカット** で確認できます |
| `pandoc.exe` が「認識されません」 | 場所の打ち間違いです。`dir C:\Users\yuu\Documents\pandoc-practice` で `pandoc.exe` がそこにあるか確かめてください（04 の C④ をしていなければ `pandoc-3.14` フォルダの中にあります） |
| `withBinaryFile: permission denied` | 04 と同じく、Word で `05-my-report.docx` を開いたままです。Word を閉じてから実行してください |
| VS Code のインストールや起動ができない | Windows 10 であることが原因の可能性があります（ステップ A）。表示された文字をそのまま教えてください |
| それでも解決しない | VS Code の Issues（https://github.com/microsoft/vscode/issues ）で症状を英語で検索してみましょう。説明書の誤りなら `microsoft/vscode-docs` の Issues です |

---

## 次に試すならこれ

VS Code を作業場にすると、次の道具は**その上に足していく**形で始められます。

1. **Python + Jupyter 拡張機能**: Stack Overflow の調査で使われている言語の 4 位（57.9%）で、2024 年から 7 ポイント増えた、と書かれています [2]。SeqKit で数えた配列の長さを表やグラフにする、といった GM の解析に使えます。
2. **WSL + WSL 拡張機能**: 01 で「Windows では動かしにくい」と書いた fastp などの Linux 用の道具を、VS Code の画面から使えるようになります [9]。
3. **conda**: Python や生物情報学の道具の「版」をプロジェクトごとに分けて管理する道具です。研究室で解析環境をそろえるときに出てきます（03 で見通しを紹介しました）。

---

## 考察: 3 つの道具が 1 つにまとまる意味

### 何が 1 つにまとまったか

| やりたいこと | 01〜04 | 05（VS Code） |
| --- | --- | --- |
| Markdown を書く | メモ帳 | エディタ（**プレビュー**・色分け・補完つき） |
| 変更を記録して送る | GitHub Desktop | **ソース管理**（Git） |
| コマンドを打つ | PowerShell（別の窓） | **統合ターミナル**（同じ PowerShell） |
| ファイルを探す | エクスプローラー | エクスプローラー + **検索（中身は ripgrep）** |

### 考察 1: 「窓を行き来しない」ことの効果は、手間の節約だけではない

一番大きな変化は、**書いた直後に、どこが変わったかが左端の色で見える**ことだと考えます。
メモ帳では「前回のコミットからどこを直したか」は、GitHub Desktop を開くまで分かりませんでした。VS Code では、書いているその場で青・緑・赤の印が付きます。
「記録すること（Git）」が、あとでまとめてやる別の作業ではなく、**書く作業の一部**になります。

研究用のコードやデータの扱い方をまとめた論文でも、**変更を小さな単位でこまめに記録すること**や、**文章も含めて版管理の対象にすること**が勧められています [31][32]。
VS Code の色付きの印は、その習慣を「意識しなくても自然に目に入る」形で後押ししてくれる、というのが今回の体験から考えたことです。

### 考察 2: それでも、個別のコマンドを学んだ意味はあった

VS Code のボタンは便利ですが、**裏で動いているのは 01〜04 で学んだものと同じ**です。

- **ソース管理のボタン**は、裏で `git` コマンドを動かしています。ステップ G② の `git log` で、ボタンでしたコミットが文字で見えたのがその証拠です。だから、ボタンで分からないことが起きたとき、**エラーの文にある `git ...` の部分を読める**ことが役に立ちます。
- **統合ターミナル**は、03 で練習した PowerShell そのものです。`.\`、場所の書き方、`道具・何をするか・何に対してか` という 3 部構成（03 の 9 節）を知らなければ、ステップ G③ の長い pandoc のコマンドは読めなかったはずです。
- **検索**の中身は ripgrep、**変換**は pandoc でした。VS Code は「道具を作る」のではなく、**世の中にある良い道具を 1 つの画面から呼び出せるようにした作業場**です。作業場の使い方だけ知っていても、そこに置く道具の使い方を知らなければ、できることは限られます。
- そして、研究室のサーバーや WSL の Linux には、VS Code の画面がない（あるいは、つなぎ方を知らないと使えない）場面があります。そのとき頼りになるのは、**コマンドで同じことができる力**です。

つまり、**順番が逆でなくてよかった**と考えます。先に VS Code から入っていたら、ボタンの裏で何が起きているか分からないまま使うことになっていたかもしれません。
コマンドと GitHub Desktop で「Git が何をしているか」「PowerShell で道具を呼ぶとはどういうことか」を一度体で覚えたからこそ、VS Code の画面を見て「あ、これはあれのことだ」と対応づけられたのだと思います。

### 考察 3: GitHub Desktop は不要になったのか

不要にはならないと考えます。VS Code と GitHub Desktop は**同じ `.git` を読み書きしているだけ**なので（ステップ F⑦）、

- **書きながらこまめにコミットする**ときは VS Code、
- **履歴を見返す・ブランチ全体を見渡す**ときは GitHub Desktop、

というように、得意な場面で使い分ければよいと思います。道具を 1 つに決めなくても、**記録（Git）が 1 つにまとまっていれば**困らない、というのが Git という仕組みのよさです。

---

## 参考文献

1. microsoft/vscode README（Code - OSS と Visual Studio Code の関係、MIT ライセンス、README の説明文）. https://github.com/microsoft/vscode/blob/main/README.md ／ ライセンス: https://github.com/microsoft/vscode/blob/main/LICENSE.txt
2. Stack Overflow. 2025 Developer Survey – Technology（Dev IDEs: Visual Studio Code 75.9%、回答 26,143 件、5 年連続で最も使われている IDE。Cloud development: Docker 71.1%。Programming languages: Python 57.9%）. https://survey.stackoverflow.co/2025/technology
3. microsoft/vscode Releases – 1.148.0（2026-11-24。Assets は Source code の 2 つのみ）. https://github.com/microsoft/vscode/releases/tag/1.148.0
4. microsoft/vscode-docs（VS Code 公式ドキュメントの原稿。2026-11-27 時点のコミット `1fe2a3e` を参照）. https://github.com/microsoft/vscode-docs
5. VS Code Docs. Requirements for Visual Studio Code（Platforms）. https://code.visualstudio.com/docs/supporting/requirements （原稿: `docs/supporting/requirements.md`）
6. Microsoft Learn. Supported versions of Windows client（Windows 10 22H2 は 2025-10-14 に更新終了。Last Updated 2026-09-29 版を参照）. https://learn.microsoft.com/windows/release-health/supported-versions-windows-client
7. VS Code Docs. FAQ（Windows 7・8・8.1 のサポート終了の節）. https://code.visualstudio.com/docs/supporting/faq （原稿: `docs/supporting/faq.md`）
8. VS Code Docs. Terminal – Getting started（View > Terminal、作業フォルダから始まること）. https://code.visualstudio.com/docs/terminal/getting-started ／ VS Code 1.109 リリースノート（Windows 10 1809 より前の版での端末の扱い）. https://code.visualstudio.com/updates/v1_109
9. VS Code Docs. Installing Visual Studio Code on Windows（User setup と System setup、インストール先、PATH、毎週の更新、Copilot CLI、WSL、`code` が認識されないとき）. https://code.visualstudio.com/docs/setup/windows （原稿: `docs/setup/windows.md`、DateApproved 11/25/2026）
10. VS Code Docs. Additional components and tools（Git は別に入れる必要がある）. https://code.visualstudio.com/docs/setup/additional-components
11. VS Code Docs. Source control FAQ（GitHub Desktop では代わりにならない、Git Credential Manager は Git for Windows に含まれる）. https://code.visualstudio.com/docs/sourcecontrol/faq
12. Git. Install for Windows（最新版 2.56.1、x64 Setup）. https://git-scm.com/install/windows
13. git-for-windows/git Releases – Git for Windows 2.56.1（2026-11-10。ファイル名と SHA-256 の表）. https://github.com/git-for-windows/git/releases/tag/v2.56.1.windows.1
14. VS Code Docs. Source control quickstart（Prerequisites: `git --version`、`git config --global user.name / user.email`、公開されること）. https://code.visualstudio.com/docs/sourcecontrol/quickstart
15. GitHub Docs. Setting your commit email address（noreply アドレス）. https://docs.github.com/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-email-preferences/setting-your-commit-email-address
16. VS Code Docs. Display Language（言語パックの推奨通知、Configure Display Language）. https://code.visualstudio.com/docs/configure/locales
17. microsoft/vscode-loc（`i18n/vscode-language-pack-ja`。発行元 MS-CEINTL）. https://github.com/microsoft/vscode-loc
18. VS Code Docs. Workspace Trust. https://code.visualstudio.com/docs/editing/workspaces/workspace-trust （quickstart [14] の Step 1 でも案内されています）
19. VS Code Docs. Repositories and remotes（Sync changes、Fetch、Publish Branch、ステータス バーの ↑↓、Credential helpers）. https://code.visualstudio.com/docs/sourcecontrol/repos-remotes
20. VS Code Docs. Markdown and VS Code（Markdown preview、Ctrl+Shift+V、Ctrl+K V）. https://code.visualstudio.com/docs/languages/markdown ／ キーの割り当ては `microsoft/vscode` の `extensions/markdown-language-features/package.json` でも確認
21. microsoft/vscode. `extensions/markdown-language-features/package.json`（依存部品: `markdown-it`、`katex` など。脚注・下付き文字の部品は含まれていない）. https://github.com/microsoft/vscode/blob/main/extensions/markdown-language-features/package.json
22. microsoft/vscode. `package.json`（依存部品 `@vscode/ripgrep-universal`）. https://github.com/microsoft/vscode/blob/main/package.json
23. VS Code Docs. Git branches and worktrees（ステータス バーからのブランチ切り替え、Git: Create Branch...、未コミットの変更があるときの切り替え）. https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees
24. VS Code Docs. Source control overview（Git のインストールが前提）. https://code.visualstudio.com/docs/sourcecontrol/overview ／ Staging and committing changes. https://code.visualstudio.com/docs/sourcecontrol/staging-commits
25. VS Code Docs. Staging and committing changes – Editor gutter indicators（緑=追加、青=変更、赤い三角=削除、クリックでインライン差分）. https://code.visualstudio.com/docs/sourcecontrol/staging-commits
26. VS Code Docs. Extension Marketplace（拡張機能は VS Code と同じ権限を持つ、1.97 以降の発行元の信頼の確認、`publisher.extension` の ID）. https://code.visualstudio.com/docs/configure/extensions/extension-marketplace
27. yzhang-gh/vscode-markdown README（Markdown All in One。キーボードショートカットの表、目次の作成）. https://github.com/yzhang-gh/vscode-markdown
28. VS Code Docs. Python in Visual Studio Code（`ms-python.python`、`ms-toolsai.jupyter`）. https://code.visualstudio.com/docs/languages/python
29. VS Code Docs. R in Visual Studio Code（`REditorSupport.r`）. https://code.visualstudio.com/docs/languages/r
30. VS Code Docs. Source control troubleshooting（Manage Unsafe Repositories、`safe.directory`）. https://code.visualstudio.com/docs/sourcecontrol/troubleshooting
31. Wilson G, Bryan J, Cranston K, Kitzes J, Nederbragt L, Teal TK. Good enough practices in scientific computing. *PLoS Comput Biol*. 2017;13(6):e1005510. https://doi.org/10.1371/journal.pcbi.1005510
32. Perez-Riverol Y, Gatto L, Wang R, et al. Ten Simple Rules for Taking Advantage of Git and GitHub. *PLoS Comput Biol*. 2016;12(7):e1004947. https://doi.org/10.1371/journal.pcbi.1004947

### 確認についての注記
- **Claude が確認したこと**: microsoft/vscode の README・ライセンス・Releases（1.148.0 の Assets がソースコードのみであること）、VS Code の公式ドキュメントの原稿（microsoft/vscode-docs、2026-11-27 時点）に書かれている手順・キーの割り当て・注意点、VS Code のソースコード内の部品（ripgrep、markdown-it）とプレビューのキーの割り当て、Git for Windows 2.56.1 の Assets の名前とハッシュ値（説明文の表と Assets の欄で一致）、git-scm.com の Windows 用ページ、Microsoft の Windows のサポート状況の一覧、Stack Overflow の 2025 年の調査の数値、Markdown All in One と日本語言語パックのリポジトリと ID。
- **確認できなかったこと**: Claude の環境は Linux なので、**Windows 10 の実機で VS Code と Git for Windows のインストーラを動かすことはできていません**。インストーラの画面の文言・順番、日本語化した後のメニューやボタンの名前（「Branch の発行」「変更の同期」など）、サインインの画面、Ctrl + @ の割り当ては、公式ドキュメントと一般的な表示にもとづく予想です。違う表示が出たら、そのまま教えてください。教材を直します。
- 練習用ファイル `05-my-report.md` は 04 のサンプルのコピーなので、数値は架空のものです。
