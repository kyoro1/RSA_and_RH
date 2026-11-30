# RSA_and_RH

リーマン予想・素数定理・RSA暗号の関係を、同僚向けに説明するための資料です。

- [スライド（Marp形式）](slides.md)：本編17枚＋付録。発表者ノート付き。
- [閲覧用スライド（HTML）](slides.html)
- [配布用スライド（PDF）](slides.pdf)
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

## 数値実験の再現

```sh
python3 prime_number_experiment.py
```

標準ライブラリだけを使い、エラトステネスのふるいで $10^7$ 以下の素数を数えます。
$x=10,100,\ldots,10^7$ について、 $\pi(x)$ 、 $x/\log x$ 、その比をMarkdownの表として標準出力に表示します。
この結果を見出し「2. 数値実験」のスライドに掲載しています。
実験は漸近的な傾向を観察するもので、証明や比の単調性を示すものではありません。