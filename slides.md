---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
lang: ja
title: リーマン予想が正しいと、なぜ素数定理が示せるのか？
description: 素数の分布からRSA・量子計算まで。本編16枚と付録。
footer: 'RH・素数定理・RSA ｜ 2026-11-30'
style: |
  section {
    font-family: "Hiragino Kaku Gothic ProN", "Yu Gothic", sans-serif;
    font-size: 26px;
    padding: 44px 58px;
    color: #17243b;
    background: #ffffff;
    justify-content: flex-start;
  }
  h1 { font-size: 36px; color: #163d77; margin-bottom: 24px; }
  h2 { font-size: 28px; color: #2563eb; }
  strong { color: #1d4ed8; }
  p, ul, ol { margin-top: 12px; margin-bottom: 12px; }
  li { margin-top: 10px; }
  table { font-size: 22px; width: 100%; }
  th { background: #eff6ff; }
  blockquote { border-left: 5px solid #2563eb; background: #eff6ff; padding: 12px 20px; }
  footer { font-size: 14px; color: #64748b; }
  section.lead { justify-content: center; background: #eff6ff; }
  section.lead h1 { font-size: 46px; line-height: 1.5; }
  section.compact { font-size: 23px; }
  section.compact table { font-size: 20px; }
  section.diagram p { margin: 4px 0; }
  section.diagram img { display: block; margin: 0 auto; }
  section.references { font-size: 23px; }
  section.references li { margin-top: 20px; }
---

<!-- _class: lead -->

# リーマン予想が正しいと、<br>なぜ素数定理が示せるのか？

## 素数の分布から、RSA・量子計算まで

**零点の位置 → 素数分布の誤差 → 素数定理**

作成日：2026年11月30日
作成支援：GPT-6.1 Sol

<!--
本編16枚、30〜35分想定。スライド1は表紙と「今日の問い」を兼ねる。
「複素関数の零点」と「整数の素数」がつながることが今日の驚き。
素数定理は1896年にRHなしで証明済み。RHはより強い誤差評価の予想。
数学上のつながりと、RSAを解く計算の難しさを分けて説明する。
数式のlogは自然対数。詳しい構成・本文はpresentation-draft.md。
-->

---

# 2. 素数定理：素数はどれくらいある？

$x$ 以下の素数の個数を $\pi(x)$ と書く。
例：$\pi(10)=4$（$2,3,5,7$）。

$$
\boxed{\pi(x)\sim\frac{x}{\log x}}\qquad(x\to\infty)
$$

「$\sim$」は、**比が1に近づく**という意味。

$$
\frac{\pi(x)}{x/\log x}\longrightarrow1
$$

> 誤差そのものではなく、**相対誤差**が0に近づく。

<!--
「無限にある」よりも、どのくらいの密度で現れるかを定量的に述べる。
より精度のよい近似はLi(x)=∫_2^x dt/log t。別のliの慣習とは定数分異なる。
-->

---

# 3. 「次の素数の場所」がわかるのか？

## 教えるのは、大域的・平均的な分布

- 大きさ $x$ 程度の整数の素数密度は、おおまかに $1/\log x$。
- 素数の間隔の平均的なスケールは $\log x$。
- **個々の素数の位置**や、すべての短い区間を決めるわけではない。

> 素数が「どれくらいあるか」と、<br>ある数の因数が「どれか」は、別の問い。

<!--
素数は独立なサイコロのような確率現象ではない。
確率という言い方は、整数をランダムに選ぶときの密度として理解する。
[x,2x]のような区間での密度は素数定理から導けるが、極端に短い区間にはそのまま適用できない。
-->

---

<!-- _class: compact -->

# 4. 歴史：素数を数える問題からRHへ

| 時期 | 出来事 | 問いの進展 |
|---|---|---|
| 古代 | ユークリッド：素数の無限性 | 無限にある |
| 18世紀 | オイラー：ゼータ関数の積表示 | 素数と解析を結ぶ |
| 18世紀末〜 | ガウス・ルジャンドル：個数の近似 | どれくらいあるか |
| 19世紀半ば | チェビシェフ：分布の評価 | 証明への足場 |
| **1859年** | **リーマン：零点と素数分布、RH** | **誤差を零点で調べる** |
| 1896年 | アダマール、ド・ラ・ヴァレ・プーサン | RHなしで素数定理を証明 |
| 1901年 | フォン・コッホ：RHと誤差評価 | RHが与える精度 |

リーマンの論文の主題は、**与えられた大きさ以下の素数の個数**。[1][2]

<!--
RHが何のために予想されたかには、素数の個数を詳しく理解する研究の中で現れた、と答える。
「素数定理を証明するためにRHが必要だった」とは説明しない。
-->

---

# 5. 素数が無限にあることを証明する

**仮に、素数が有限個しかないとする。**

1. すべての素数を $p_1,p_2,\ldots,p_r$ と並べる。
2. 全部掛けて、1を足す：$N=p_1p_2\cdots p_r+1$。
3. $N$ は、どの $p_i$ で割っても**余りが1**。
4. $N>1$ なので素因数 $q$ がある。でも $q$ はリストにない！

$$
\boxed{\text{「全部並べた」に矛盾。したがって素数は無限にある。}}
$$

<!--
式を示したところで「並べた素数で割ると？」と考えてもらう。
例：2×3×5+1=31。ただしN自体が必ず素数になるわけではない。
2×3×5×7×11×13+1=30031=59×509でも、素因数は元のリストにない。
どんな有限リストからも外へ出られるのが要点。
次へ：「無限にある」は短く証明できるが、「何個あるか」「近似の誤差」は？
-->

---

# 6. ゼータ関数：なぜ素数が出てくる？

$s=\sigma+it$ を複素数とする。$\operatorname{Re}(s)>1$ で、

$$
\zeta(s)=\sum_{n=1}^{\infty}\frac1{n^s}
=\prod_{p:\,\text{素数}}\frac1{1-p^{-s}}
$$

## すべての整数の和 ＝ すべての素数の積

- 等比級数を展開すると、素因数分解の一意性で各整数が1回ずつ現れる。
- RHを述べるため、この関数をさらに**解析接続**する。

<!--
各因子は1+p^(-s)+p^(-2s)+…と展開できる。
この級数・積がそのまま使えるのは実部が1より大きい領域。
解析接続した関数はs=1に単純な極を持つ。
-->

---

<!-- _class: diagram -->

# 7. リーマン予想（RH）とは何か？

**非自明な零点 $\rho$ は、すべて $\operatorname{Re}(\rho)=1/2$ 上にある。**

![w:820 複素平面の臨界帯と臨界線。零点はRHが主張する配置の模式図。](images/riemann-hypothesis-complex-plane.svg)

<!--
零点は解析接続したζが0になる点。
自明な零点は−2,−4,…。非自明な零点は実部0と1の間の臨界帯にある。
RHはそれらがすべて中央の臨界線に乗るという主張。
青い点は模式図で、虚部や間隔は実際の値・縮尺を表さない。
RHは実部の位置を制約するのであって、虚部の値を具体的に決める予想ではない。
有限個の計算確認は、すべてについての証明とは異なる。[2]
-->

---

# 8. 証明の地図：RHはどこで効く？

$$
\text{RH}\ \Longrightarrow\
\boxed{\psi(x)=\underbrace{x}_{\text{主項}}
+\underbrace{O(\sqrt{x}\log^2x)}_{\text{誤差}}}
$$

$$
\Longrightarrow\quad\psi(x)\sim x
\quad\Longrightarrow\quad\pi(x)\sim\frac{x}{\log x}
$$

- $\psi(x)$ は、素数を解析で扱いやすくした**重み付きの個数**。
- 零点の位置が揺らぎを決め、RHがその成長を強く抑える。
- 本編では誤差評価を既知の結果として使い、**最後の一歩**を見る。

<!--
O(g(x))は十分大きなxで誤差の絶対値がある定数倍のg(x)以下になる意味。
誤差がちょうどその大きさになるという主張ではない。
最初の矢印には明示公式、零点数評価、打切りの剰余評価が必要。詳細は付録A・B。
重みを外す計算は付録C。
-->

---

# 9. 誤差が主項より小さいから、素数定理

主項 $x$ で割ると、

$$
\frac{\psi(x)}x
=1+O\left(\frac{\log^2x}{\sqrt{x}}\right)
\longrightarrow1
$$

重み付きの個数から通常の個数へ戻すと、

$$
\psi(x)\sim x\quad\Longleftrightarrow\quad
\pi(x)\sim\frac{x}{\log x}
$$

**したがって、RHから素数定理が従う。**

※ 細かい式変形・誤差評価の導出は **Appendix（付録A〜C）**へ。

<!--
θ(x)=Σ_{p≤x}log p とおく。ψとの違いは素数べきの分で、主項xに比べて小さい。
θからπへは部分和分で重みを外す。
RHならπ(x)=Li(x)+O(√x log x)も得られ、この評価はRHと同値。
素数定理の通常の解析的証明は、より弱いζ(1+it)≠0（t≠0）で足りる。
素数定理はRHなしで証明済み。RHは平均からのずれに関する強い主張。
-->

---

<!-- _class: compact -->

# 10. RSA①：小さな素数で鍵を作る

**公開鍵は配ってよい。秘密鍵は手元に置く。**
説明用に $p=5,\ q=11$ を選ぶ。

| 手順 | 一般的な式・条件 | 今回の数値 |
|---|---|---|
| 素数を選ぶ | 異なる素数 $p,q$ | $5,\ 11$ |
| 掛け合わせる | $n=pq$ | $55$ |
| 最小公倍数 | $\lambda(n)=\operatorname{lcm}(p-1,q-1)$ | $\operatorname{lcm}(4,10)=20$ |
| 公開指数 | $\gcd(e,\lambda(n))=1$ | $e=3$ |
| 秘密指数 | $ed\equiv1\pmod{\lambda(n)}$ | $d=7$（$3\cdot7=20+1$） |

**公開：$(n,e)=(55,3)$　／　秘密：$d=7,\ p=5,\ q=11$**

※ 学習用の小さな数で、安全性はない。

<!--
互いに素は共通の正の約数が1だけという意味。
3dを20で割った余りが1になる数を探すとd=7。
実用では適切な乱数から大きな素数を生成し、指数にも規格上の条件を適用する。
e=3は説明用であり、実用設定の推奨ではない。
-->

---

# 11. RSA②：暗号化して、元に戻す

公開鍵 $(n,e)=(55,3)$、秘密指数 $d=7$。メッセージは $m=2$。

## 暗号化：公開鍵を使う

$$
c\equiv m^e\pmod n
\qquad 2^3\bmod55=\boxed{8}
$$

## 復号：秘密指数を使う

$$
m\equiv c^d\pmod n
\qquad 8^7=55\cdot38{,}130+\boxed{2}
$$

**$2\ \xrightarrow{\text{暗号化}}\ 8\ \xrightarrow{\text{復号}}\ 2$**
※ 実用では生のRSA演算だけでなく、RSA-OAEPなどの適切な方式を使う。

<!--
0≤m<nの整数を考える。余りを取る操作を順に説明する。
8^7=2,097,152。実際には巨大なべき乗をそのまま計算する必要はない。
8²≡9、8⁴≡26、8⁷≡26×9×8=1872≡2 (mod55)。
正しく復号できる理由はフェルマーの小定理と中国剰余定理。
暗号化はRSA-OAEP、署名はRSA-PSSなど用途別の方式を使う。
署名を単に「秘密鍵で暗号化」とは説明しない。[5]
-->

---

# 12. RSA：作るのは簡単、戻すのは難しい

## 鍵を作る側

$p,q$ を選ぶ → $n=pq$ を掛け算する。

## 攻撃する側

公開された $n$ から、元の $p,q$ を求めたい。

- 掛け算も素数判定も、効率的にできる。
- 十分大きく適切に生成された $n$ の素因数分解には、<br>**古典計算で実用的な一般解法が知られていない**。

<!--
因数分解できればλ(n)がわかり、dを計算できる。
ただし一般のRSA反転と因数分解が同値だと証明されているわけではない。
因数分解の古典的な計算困難性自体も証明済みではない。
安全性は鍵生成、大きさ、利用方式、実装にも依存する。
公開鍵暗号すべてがRSA型ではなく、楕円曲線では離散対数問題、耐量子方式では格子問題などを使う。
-->

---

<!-- _class: compact -->

# 13. 素数定理は、RSAの鍵生成の背景にある

**「素数候補がおおまかに何回で見つかるか」の根拠が素数定理。**

$$
\pi(x)\sim\frac{x}{\log x}
\quad\Longrightarrow\quad
\frac{\pi(x)}x\sim\frac1{\log x}
$$

$k$ ビット程度の整数では密度は約 $1/(k\log2)$。
奇数だけを候補にすると、約 $2/(k\log2)$。

> **1024ビットの奇数なら、平均的には約355候補につき1個。**

これは漸近的な目安であり、有限の桁数で完全に一致する式ではない。
**密度の見積もりは素数定理、個々の判定は素数判定法。RHは不要。**

<!--
厳密なkビット区間[2^(k−1),2^k)にも素数定理を両端に適用すると、
(π(2^k)−π(2^(k−1)))/(2^k−2^(k−1)) ∼ 1/(k log2)となる。
大きなkではその範囲の素数はすべて奇数なので、候補を奇数に絞ると密度は約2倍。
一様に候補を選ぶモデルで期待候補数はk log2/2。k=1024なら約355。
小素数でのふるい落としや公開指数との互いに素条件などで実際の手順は変わる。
RSA-2048では通常1024ビット程度の素数を2つ選ぶ。判定はMiller–Rabinなど。
RSAの鍵生成がRHに依存しているわけではない。
-->

---

# 14. RHが証明されたら、RSAは解ける？

| 問題 | 問いたいこと |
|---|---|
| 素数分布 | $x$ 以下に素数は何個あるか？ |
| 素数判定 | 与えた整数は素数か？ |
| 素因数分解 | 与えた合成数は、どの素数の積か？ |

## これらは別の問題

> **RHが正しいという事実だけから、<br>RSAを効率的に解く方法は知られていない。**

<!--
密度がわかっても、公開された積nの因数は特定できない。
将来RHの証明から新手法が生まれる可能性まで否定するのではなく、既知の含意を区別している。
GRHを仮定して解析するアルゴリズムもあるが、通常のRHと混同しない。
素数判定にはRHやGRHを仮定しない決定的多項式時間アルゴリズムAKSもある。
-->

---

<!-- _class: compact -->

# 15. 「暗号が解かれた」というニュースの読み方

**何を・どの条件で・どの規模まで解いたか？**

| 発表の内容 | 区別したいこと |
|---|---|
| 小さい整数の素因数分解に成功 | 大規模RSAにも拡張できるか |
| 量子計算の資源見積もりを改善 | 実機での解読か、仮定付きの試算か |
| 鍵生成・実装の欠陥を攻撃 | RSA全体の数学的な破綻とは別 |
| 別の公開鍵方式を解読 | 対象の方式とパラメータは何か |

例：Googleの2025年のRSA-2048資源見積もりは、**実機解読ではない**。[6]
NISTは将来の脅威に備え、耐量子方式への移行を促している。[7][8]

**素因数分解の高速化は脅威だが、素数定理の破綻・改善の話ではない。**

<!--
情報確認日は2026年11月30日。全ニュースの網羅ではない。
Shor（1994）は十分な規模の誤り訂正量子計算機で因数分解を多項式時間にする。RHは不要。
Google（2025年5月）の試算は100万未満の物理量子ビット、1週間未満。
特定のハードウェア・誤り訂正等の仮定がある。最新見積もりの断定ではない。
NIST（2026年7月）は当該時点の量子計算機は小さく不安定だが移行準備が必要と説明。
これはどこにも解読能力がないことの証明ではない。
NISTは2024年にML-KEM（鍵カプセル化）、ML-DSA・SLH-DSA（署名）を標準化。
Harvest now, decrypt laterの懸念もある。
RSA署名鍵を解読できることと、過去の全TLS通信を復号できることは同じではない。
-->

---

# 16. まとめ：関係しているが、同じ問題ではない

$$
\boxed{\text{RH}}
\ \Longrightarrow\
\boxed{\text{強い誤差評価}}
\ \Longrightarrow\
\boxed{\text{素数定理}}
$$

1. 素数定理は**平均**、RHは**平均からのずれ**の話。
2. RHから素数定理が従うのは、**相対誤差が0に近づく**から。
3. 素数を**数える・判定する・素因数分解する**ことは区別する。

> 素数定理 → 素数の密度 → RSAの鍵生成の背景<br>
> 素因数分解の高速化 → RSAへの脅威

<!--
本編はここまで。以降は質疑応答・詳しい説明のための付録。
-->

---

<!-- _class: lead -->

# Appendix

## 証明の詳細・補足・参考資料

- **A**：RHから誤差評価へ（旧スライド9〜12）
- **B**：明示公式と零点の和
- **C**：重みを外して素数定理へ
- **D**：よくある質問

---

# A.1 なぜ $\pi(x)$ ではなく $\psi(x)$ を使う？

素数のべき $p^k$ に $\log p$ の重みをつけて数える：

$$
\psi(x)=\sum_{p^k\le x}\log p=\sum_{n\le x}\Lambda(n),
\qquad
\Lambda(n)=
\begin{cases}
\log p& n=p^k,\ k\ge1,\\
0&\text{それ以外}.
\end{cases}
$$

すると $\operatorname{Re}(s)>1$ で、

$$
-\frac{\zeta'(s)}{\zeta(s)}
=\sum_{n=1}^{\infty}\frac{\Lambda(n)}{n^s}.
$$

**素数の情報が、ゼータ関数の対数微分に入っている。**

<!--
ψ(10)では2,3,4,5,7,8,9が寄与する。
4と8はそれぞれlog2、9はlog3を加える。
オイラー積の対数を取り微分するとこの重みが自然に現れる。
-->

---

# A.2 明示公式：主項と零点の寄与

構造だけを書くと、

$$
\underbrace{\psi(x)}_{\text{素数の情報}}
\ \approx\
\underbrace{x}_{\text{主項}}
-
\underbrace{\sum_\rho\frac{x^\rho}{\rho}}_{\text{零点から来る揺らぎ}}.
$$

- $s=1$ の極から、主項 $x$ が出る。
- 非自明な零点 $\rho$ から、$-x^\rho/\rho$ が出る。

**素数分布の誤差を、ゼータ関数の零点で記述できる。**
※ これは略式。厳密な形と和の意味は付録B。[3]

<!--
係数を取り出す複素積分でψを表し、積分経路を動かして留数を拾う。
和は勝手な順番で足してよいわけではない。
-->

---

# A.3 RHの効果：振幅が平方根になる

$\rho=\beta+i\gamma$ と書くと、

$$
x^\rho=x^\beta e^{i\gamma\log x},
\qquad |x^\rho|=x^\beta.
$$

RHなら $\beta=1/2$ なので、

$$
\left|\frac{x^\rho}{\rho}\right|=\frac{\sqrt{x}}{|\rho|}.
$$

**零点の実部が、誤差に現れる $x$ の指数を決める。**
ただし、無限個の項を足すため、**和全体の評価**も必要。

<!--
虚部は振動の速さ、実部は振幅の成長を決める。
各項が平方根程度だから無限和も同じ、と飛躍してはいけない。
実数値の寄与は共役な零点を組にして理解できる。
-->

---

# A.4 無限個の零点をどう扱う？

高さ $T$ までで打ち切ると、零点数の評価から、

$$
\sum_{|\operatorname{Im}\rho|\le T}\frac1{|\rho|}
=O(\log^2T).
$$

RHのもとで打切り和は $O(\sqrt{x}\log^2T)$。
**さらに打切り誤差も制御し**、適切に $T$ を $x$ 程度に選ぶと、

$$
\boxed{\psi(x)=x+O(\sqrt{x}\log^2x)}.
$$

明示公式・零点数評価・剰余評価を組み合わせた結果。[3][4]

<!--
各項の評価だけでは不十分で、省略した部分の影響も含めた剰余評価が必要。
半整数で評価して単調性で一般の実数に拡張する方法を付録B.3で補う。
-->

---

<!-- _class: compact -->

# B.1 明示公式の厳密な形

$x>1$ とし、ジャンプの位置では左右の値の平均を取る：

$$
\psi_0(x)=\frac{\psi(x-0)+\psi(x+0)}2.
$$

$$
\boxed{
\psi_0(x)=x-\sum_\rho\frac{x^\rho}{\rho}
-\log(2\pi)-\frac12\log(1-x^{-2})
}
$$

- $\rho$ は、重複度込みの非自明な零点。
- 和は $|\operatorname{Im}\rho|\le T$ で対称的に打ち切り、$T\to\infty$。
- 素数べきでない $x$ では $\psi_0(x)=\psi(x)$。
- 最後の項は自明な零点の寄与。**絶対収束する和として扱わない。**

<!--
この等式の導出そのものは省略する。参考資料[3]と解析的整数論の標準的な明示公式を参照。
-->

---

# B.2 零点の個数から、重み付き和へ

$0<\operatorname{Im}\rho\le T$ の零点数は $N(T)=O(T\log T)$。

部分和分により、低い零点を別に扱うと、

$$
\sum_{0<|\operatorname{Im}\rho|\le T}\frac1{|\rho|}
=O(\log^2T).
$$

RHなら、

$$
\left|\sum_{|\operatorname{Im}\rho|\le T}\frac{x^\rho}{\rho}\right|
\le\sqrt{x}\sum_{|\operatorname{Im}\rho|\le T}\frac1{|\rho|}
=O(\sqrt{x}\log^2T).
$$

<!--
直感的には∫(1/t)dN(t)=O(log T+∫(log t)/t dt)=O(log²T)。
これは有限の打切り和の評価であり、ψ全体の評価には剰余の制御が残る。
-->

---

# B.3 残る技術：打切りの剰余を制御する

1. まず、半整数 $x$ で評価する。
2. 零点の高さを避けて、$T$ を $x$ 程度に選ぶ。
3. 標準的な打切り公式で、剰余を $O(\log^2x)$ に抑える。
4. 一般の実数 $x$ は、前後の半整数で挟み、単調性で拡張する。

$$
\boxed{\psi(x)=x+O(\sqrt{x}\log^2x)}
$$

**ここでは打切り公式と剰余評価を、既知の解析的定理として使う。**
導出をすべて再現した証明ではなく、証明の骨格を示している。[3][4]

---

# C.1 素数べきの寄与を取り除く

$$
\vartheta(x)=\sum_{p\le x}\log p
$$

とおくと、

$$
0\le\psi(x)-\vartheta(x)
=\sum_{\substack{p^k\le x\\k\ge2}}\log p
=O(\sqrt{x}\log^2x)=o(x).
$$

したがって、

$$
\psi(x)\sim x\quad\Longrightarrow\quad\vartheta(x)\sim x.
$$

<!--
粗い評価で十分。k≥2ならp≤√x。kはO(log x)個、各重みは高々log x。
素数の個数を粗く√xで抑えればこの上界が得られる。
-->

---

<!-- _class: compact -->

# C.2 部分和分で $\log p$ の重みを外す

$x\ge2$ で、

$$
\pi(x)=\frac{\vartheta(x)}{\log x}
+\int_2^x\frac{\vartheta(t)}{t\log^2t}\,dt.
$$

$\vartheta(t)\sim t$ を使うと、最初の項は $x/\log x$ と漸近的に等しく、

$$
\text{積分項}
=O\left(\frac{x}{\log^2x}\right)
=o\left(\frac{x}{\log x}\right).
$$

$$
\boxed{\pi(x)\sim\frac{x}{\log x}}
$$

<!--
RHからの強い評価を保ったまま同じ操作をするとπ(x)=Li(x)+O(√x log x)。
-->

---

# D. よくある質問

**RHが偽なら、素数定理も崩れる？**
→ 崩れない。素数定理はRHなしで証明済み。

**RHがなくても素数定理を示せるのに、なぜ重要？**
→ 比が1に近づくだけでなく、近似の**精度・誤差の大きさ**がわかる。

**素数定理はRSAの安全性を証明している？**
→ いない。素数の供給量と、計算困難性は別問題。

**量子計算機ができたら、すべての暗号が終わる？**
→ 方式ごとに異なる。共通鍵暗号・耐量子方式も区別する。

---

<!-- _class: references -->

# 参考資料：数学

1. [Clay Mathematics Institute：Riemann's 1859 Manuscript](https://www.claymath.org/collections/riemanns-1859-manuscript/)
   — 1859年論文の主題と、素数定理への歴史的つながり。
2. [Clay Mathematics Institute：Riemann Hypothesis](https://www.claymath.org/millennium/riemann-hypothesis/)
   — RHの定式化と、平均からの偏差という位置づけ。
3. [NIST DLMF §25.16：Mathematical Applications](https://dlmf.nist.gov/25.16)
   — $\psi$ 関数、明示公式、素数定理・RHと誤差評価の関係。
4. [Lee and Nosal：Sharper bounds … assuming the RH](https://arxiv.org/abs/2312.05628)
   — RH下の素数計数関数の誤差評価。

---

<!-- _class: references -->

# 参考資料：RSA・量子計算

5. [NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)
   — RSAを含む整数因数分解型の鍵確立方式・鍵生成。
6. [Google：Tracking the Cost of Quantum Factoring](https://blog.google/security/tracking-cost-of-quantum-factori/)（2025-05-23）
   — 資源見積もり。実機によるRSA-2048解読ではない。
7. [NIST：Quantum Computers May Put Internet Traffic at Risk …](https://www.nist.gov/blogs/taking-measure/quantum-computers-may-put-internet-traffic-risk-nist-safeguarding-computers-new)（2026-07-30）
   — 当該時点の状況と、移行準備の必要性。
8. [NIST：First 3 Finalized Post-Quantum Encryption Standards](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)（2024-08-13）
   — ML-KEM、ML-DSA、SLH-DSAの標準化。

情報確認日：2026年11月30日。ニュースは発表直前にも再確認する。
