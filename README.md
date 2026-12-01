# RSA_and_RH

日本語 | [English](#english)

リーマン予想・素数定理・RSA暗号の関係を、同僚向けに説明するための資料です。

- [スライド（Marp形式）](slides.md)：本編17枚＋付録。発表者ノート付き。
- [閲覧用スライド（HTML）](slides.html)
- [配布用スライド（PDF）](slides.pdf)
- 英語版：[Markdown](slides_en.md) / [HTML](slides_en.html) / [PDF](slides_en.pdf)
- [素数定理の数値実験（Python）](prime_number_experiment.py)
- [発表構成・本文ドラフト](presentation-draft.md)
  - 中心の問い：リーマン予想が正しいとすると、どうやって素数定理を示せるのか？
  - 素数定理の歴史、RSAの基本、量子計算・暗号解読のニュースとの関係も整理します。

## スライドの閲覧・編集

- HTMLはブラウザーで開き、矢印キーでページを移動できます。
- MarkdownはVS CodeのMarp対応プレビューで表示・編集できます。
- 発表者ノートはMarkdown内のHTMLコメントに記載しています。
- Markdownを変更した場合は、Marpのエクスポート機能でHTML・PDFを再出力してください。
- 図は[複素平面](images/riemann-hypothesis-complex-plane.svg)と[RSAの模式図](images/rsa-public-private-flow.svg)のSVGを参照します。HTMLを別の場所へコピーする場合は、`images` フォルダーも一緒に配置してください。
- 英語版は発表者ノート・図中のラベルも英訳しています。日本語版と同じ構成・数値例・参考資料を使っています。

## 数値実験の再現

```sh
python3 prime_number_experiment.py
```

標準ライブラリだけを使い、エラトステネスのふるいで $10^7$ 以下の素数を数えます。
$x=10,100,\ldots,10^7$ について、 $\pi(x)$ 、 $x/\log x$ 、その比をMarkdownの表として標準出力に表示します。
この結果を見出し「2. 数値実験」のスライドに掲載しています。
実験は漸近的な傾向を観察するもので、証明や比の単調性を示すものではありません。

## 分からないところはGitHub Copilotに聞いてみる

内容が分かりにくいときは、このリポジトリをcloneし、VS Codeなどで開いてGitHub Copilotに質問してみるのもおすすめです。
スライドやコードを参照するように伝えると、具体的な箇所に沿って説明を求められます。

```sh
git clone https://github.com/kyoro1/RSA_and_RH.git
cd RSA_and_RH
```

質問の例：

- 「slides.mdの項番9で、誤差を主項で割るとなぜ0に近づくのか、やさしく説明して」
- 「RSAの数値例で、なぜ8から2に戻せるのか、計算を順番に見せて」
- 「prime_number_experiment.pyのふるいの仕組みを説明して」

GitHub Copilotを利用できる環境が必要です。AIの回答には誤りもあり得るため、数式や重要な主張は参考資料でも確認してください。

---

## English

### Why does the Riemann hypothesis imply the prime number theorem?

A presentation for software engineers curious about the connections between the Riemann hypothesis (RH), the prime number theorem (PNT), and RSA.
The central idea: RH gives a strong error bound for prime distribution, and that error becomes negligible relative to the main term.
The presentation also explains why counting primes, testing primality, and factoring integers are different problems.

- **English slides:** [Markdown with speaker notes](slides_en.md) / [HTML](slides_en.html) / [PDF](slides_en.pdf)
- **Japanese slides:** [Markdown](slides.md) / [HTML](slides.html) / [PDF](slides.pdf)
- [Prime-counting experiment (Python)](prime_number_experiment.py)
- [Detailed outline and draft (Japanese)](presentation-draft.md)

Both decks contain 17 main slides, including the title slide, plus appendices and references: 30 pages in total.
Allow about 35 minutes for the main presentation.
Topics include the history of PNT, a numerical experiment, RH and its implication for PNT, a small RSA example, and how to interpret quantum-computing headlines.

### Viewing and editing

- Open the HTML deck in a browser and use the arrow keys to navigate.
- Edit the Markdown with a Marp-compatible preview, such as Marp for VS Code.
- Speaker notes are stored in HTML comments in the Markdown.
- After editing, export the corresponding HTML and PDF again with Marp.
- English diagrams: [complex plane](images/riemann-hypothesis-complex-plane_en.svg) and [RSA workflow](images/rsa-public-private-flow_en.svg).
  When moving the HTML deck, keep the `images` folder alongside it.
- The English deck includes translated notes and diagram labels, with the same structure, numerical examples, and references as the Japanese version.

Created November 30, 2026; updated December 1, 2026. Prepared with assistance from GPT-6.1 Sol.
News sources were checked on November 30, 2026; recheck them before presenting.

### Reproducing the numerical experiment

```sh
python3 prime_number_experiment.py
```

The script uses only the Python standard library.
It counts primes up to $10^7$ using the sieve of Eratosthenes and prints a Markdown table of $\pi(x)$, $x/\log x$, and their ratio for $x=10,100,\ldots,10^7$.
The results appear in slide item "2. A numerical experiment."
The experiment illustrates the asymptotic trend; it is not a proof and does not establish monotonic convergence.

### Questions? Explore the material with GitHub Copilot

If something is unclear, try cloning this repository, opening it in an editor such as VS Code, and asking GitHub Copilot.
Point it to the relevant slide or code file so you can work through a specific explanation together.

```sh
git clone https://github.com/kyoro1/RSA_and_RH.git
cd RSA_and_RH
```

For example:

- "In item 9 of slides_en.md, why does the error divided by the main term tend to zero? Explain it intuitively."
- "Walk me through how the RSA example recovers 2 from 8, one calculation at a time."
- "Explain how the sieve in prime_number_experiment.py works."

You will need access to GitHub Copilot. AI-generated explanations can be wrong, so check formulas and important claims against the cited references.