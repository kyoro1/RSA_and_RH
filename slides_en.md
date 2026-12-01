---
marp: true
theme: default
size: 16:9
paginate: true
math: katex
lang: en
title: Why Does the Riemann Hypothesis Imply the Prime Number Theorem?
description: From prime distribution to RSA and quantum computing. 17 main slides plus appendices.
footer: 'RH, Primes & RSA | Updated: 2026-12-01'
style: |
  section {
    font-family: Arial, Helvetica, sans-serif;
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
  section.lead h1 { font-size: 46px; line-height: 1.4; }
  section.compact { font-size: 23px; }
  section.compact table { font-size: 20px; }
  section.diagram p { margin: 4px 0; }
  section.diagram img { display: block; margin: 0 auto; }
  section.references { font-size: 23px; }
  section.references li { margin-top: 20px; }
---

<!-- _class: lead -->

# Why Does the Riemann Hypothesis<br>Imply the Prime Number Theorem?

## From prime distribution to RSA and quantum computing

**Zeros of ζ → error bounds → the prime number theorem**

Created: November 30, 2026 | Updated: December 1, 2026
Prepared with assistance from GPT-6.1 Sol

<!--
Allow about 35 minutes for the 17 main slides, including this title slide.
The surprising connection is between zeros of a complex function and ordinary prime numbers.
The prime number theorem was proved in 1896 without assuming RH.
RH makes a stronger claim about the error in prime-counting estimates.
Keep mathematical implications separate from the computational difficulty of breaking RSA.
Throughout, log means the natural logarithm.
-->

---

# 1. The prime number theorem: how many primes?

Let $\pi(x)$ count the primes at most $x$.
For example, $\pi(10)=4$: the primes are $2,3,5,7$.

$$
\boxed{\pi(x)\sim\frac{x}{\log x}}\qquad(x\to\infty)
$$

The symbol "$\sim$" means that **the ratio tends to 1**:

$$
\frac{\pi(x)}{x/\log x}\longrightarrow1.
$$

> The **relative error** tends to zero, not necessarily the absolute error.

<!--
This is more informative than saying there are infinitely many primes: it quantifies their density.
A more accurate approximation is Li(x)=∫_2^x dt/log t.
Another common definition, li(x), differs from this convention by a constant.
-->

---

<!-- _class: compact -->

# 2. A numerical experiment: does the ratio approach 1?

Count primes with the sieve of Eratosthenes and compare $\pi(x)$ with $x/\log x$.

| $x$ | $\pi(x)$ (exact) | $x/\log x$ | Ratio $\pi(x)/(x/\log x)$ |
|---:|---:|---:|---:|
| 10 | 4 | 4.34 | 0.921034 |
| 100 | 25 | 21.71 | 1.151293 |
| 1,000 | 168 | 144.76 | 1.160503 |
| 10,000 | 1,229 | 1,085.74 | 1.131951 |
| 100,000 | 9,592 | 8,685.89 | 1.104320 |
| 1,000,000 | 78,498 | 72,382.41 | 1.084490 |
| 10,000,000 | 664,579 | 620,420.69 | 1.071175 |

**The larger values suggest convergence to 1. It need not be monotonic, and this is not a proof.**

Reproduce: `python3 prime_number_experiment.py` (standard library only)

<!--
These rows are the actual output of prime_number_experiment.py.
The prime counts are exact. The approximation is shown to two decimal places;
the ratio is calculated before rounding.
From 100 to 1,000, the ratio actually moves farther from 1.
From 1,000 to 10^7, it falls from 1.160503 to 1.071175.
Even at 10^7, the error relative to x/log x is about 7.1%: convergence is slow.
No finite collection of computations proves a limit as x tends to infinity.
-->

---

# 3. Does this tell us where the next prime is?

## It describes the big picture, not every local detail

- Around size $x$, the density of primes is roughly $1/\log x$.
- The average scale of gaps between primes is $\log x$.
- This does **not** locate each prime or describe every short interval.

> "How many primes are there?" and<br>"Which primes divide this number?" are different questions.

<!--
Primality is not a sequence of independent coin flips.
Probability here refers to density when an integer is sampled at random.
The density in intervals such as [x,2x] follows from the prime number theorem.
Do not apply the same reasoning to arbitrarily short intervals.
-->

---

<!-- _class: compact -->

# 4. From counting primes to RH: a brief history

| When | Milestone | What changed? |
|---|---|---|
| Antiquity | Euclid: infinitely many primes | Primes never run out |
| 18th century | Euler: the product formula for ζ | Primes meet analysis |
| Late 18th century onward | Gauss and Legendre: estimates | How many primes? |
| Mid-19th century | Chebyshev: distribution bounds | Progress toward a proof |
| **1859** | **Riemann: zeros, prime distribution, RH** | **Study errors via zeros** |
| 1896 | Hadamard; de la Vallée Poussin | PNT proved without RH |
| 1901 | von Koch: RH and error bounds | Sharper precision under RH |

Riemann's paper studied **the number of primes below a given bound**. [1][2]

<!--
RH arose while Riemann was investigating prime counting in greater detail.
Do not say that RH was necessary to prove the prime number theorem (PNT).
-->

---

# 5. A short proof that there are infinitely many primes

**Suppose there were only finitely many primes.**

1. List them all: $p_1,p_2,\ldots,p_r$.
2. Multiply them and add 1: $N=p_1p_2\cdots p_r+1$.
3. Dividing $N$ by any listed prime leaves **remainder 1**.
4. Since $N>1$, it has a prime divisor $q$. But $q$ is not on the list!

$$
\boxed{\text{A contradiction. There must be infinitely many primes.}}
$$

<!--
Pause at the formula and ask what happens when we divide by any listed prime.
Example: 2×3×5+1=31. However, N itself need not be prime.
2×3×5×7×11×13+1=30031=59×509 still has prime factors outside the list.
The point is that we can escape any finite list.
Transition: infinitude has a short proof, but how many primes are there,
and how accurate are our estimates?
-->

---

<!-- _class: compact -->

# 6. The ζ function: where do primes enter?

Let $s=\sigma+it$ be complex. For $\operatorname{Re}(s)>1$,

$$
\zeta(s)=\sum_{n=1}^{\infty}\frac1{n^s}
=\prod_{p:\,\text{prime}}\frac1{1-p^{-s}}.
$$

## A sum over all integers = a product over all primes

- Expand each geometric series: unique factorization supplies every integer once.
- **Analytic continuation** extends a holomorphic function to a larger domain,<br>preserving its values on the original domain.
- For $\zeta(s)$: from $\operatorname{Re}(s)>1$ to **the entire complex plane except $s=1$**.

<!--
Each factor expands as 1+p^(-s)+p^(-2s)+...
The original series and product are valid in the half-plane Re(s)>1.
Informally, holomorphic means smooth in the complex-analytic sense.
More precisely, it means complex differentiable in a neighborhood of each point.
The original variable is already complex: this is not an extension from real to complex inputs.
We do not simply sum the same series where it diverges.
We extend the function so it agrees with the original where the series converges.
The continued ζ function has a simple pole at s=1.
-->

---

<!-- _class: diagram -->

# 7. What is the Riemann hypothesis?

A **zero** is a complex number $\rho$ satisfying $\zeta(\rho)=0$ after continuation.

**RH: every nontrivial zero $\rho$ lies on the line $\operatorname{Re}(\rho)=1/2$.**

![w:760 The critical strip and critical line. Dots illustrate the configuration asserted by RH, not actual zero heights.](images/riemann-hypothesis-complex-plane_en.svg)

<!--
The trivial zeros are −2,−4,... . Nontrivial zeros lie in the critical strip 0<Re(s)<1.
RH says all nontrivial zeros lie on its central vertical line, the critical line.
The dots are schematic; their heights and spacing are not numerical data or to scale.
RH constrains the real parts, rather than specifying the imaginary parts.
Checking finitely many zeros computationally is not a proof about all zeros. [2]
-->

---

# 8. The proof roadmap: where does RH help?

$$
\text{RH}\ \Longrightarrow\
\boxed{\psi(x)=\underbrace{x}_{\text{main term}}
+\underbrace{O(\sqrt{x}\log^2x)}_{\text{error}}}
$$

$$
\Longrightarrow\quad\psi(x)\sim x
\quad\Longrightarrow\quad\pi(x)\sim\frac{x}{\log x}.
$$

- $\psi(x)$ is a **weighted prime count**, better suited to analysis.
- Zeros describe the fluctuations; RH strongly limits their growth.
- We will use the error bound as a known result and focus on **the final step**.

<!--
O(g(x)) means the absolute error is bounded by a constant times g(x) for all sufficiently large x.
It is an upper bound, not a claim that the error is always that large.
The first implication uses an explicit formula, a zero-counting estimate,
and a truncation-error bound; see Appendices A and B.
Appendix C explains how to remove the weights.
-->

---

# 9. The error becomes negligible relative to the main term

Divide by the main term $x$:

$$
\frac{\psi(x)}x
=1+O\left(\frac{\log^2x}{\sqrt{x}}\right)
\longrightarrow1.
$$

Returning from weighted counts to ordinary prime counts,

$$
\psi(x)\sim x\quad\Longleftrightarrow\quad
\pi(x)\sim\frac{x}{\log x}.
$$

**So RH implies the prime number theorem.**

The algebra and the derivation of the error bound are in **Appendices A-C**.

<!--
Set θ(x)=Σ_{p≤x}log p. The difference between ψ and θ comes from higher prime powers,
and is negligible compared with x. Partial summation removes the log p weights.
RH also gives π(x)=Li(x)+O(√x log x), a bound equivalent to RH.
The usual analytic proof of PNT needs the weaker fact ζ(1+it)≠0 for t≠0.
PNT is already proved without RH; RH makes a stronger claim about deviations.
-->

---

<!-- _class: compact -->

# 10. RSA, part 1: build a key with small primes

**Share the public key. Keep the private key to yourself.**
For a toy example, choose $p=5,\ q=11$.

| Step | General rule | Our example |
|---|---|---|
| Choose primes | Distinct primes $p,q$ | $5,\ 11$ |
| Multiply | $n=pq$ | $55$ |
| Take the LCM | $\lambda(n)=\operatorname{lcm}(p-1,q-1)$ | $\operatorname{lcm}(4,10)=20$ |
| Public exponent | $\gcd(e,\lambda(n))=1$ | $e=3$ |
| Private exponent | $ed\equiv1\pmod{\lambda(n)}$ | $d=7$: $3\cdot7=20+1$ |

**Public: $(n,e)=(55,3)$ | Secret: $d=7,\ p=5,\ q=11$**

These tiny numbers illustrate the mechanism. They provide no security.

<!--
Coprime means that the only common positive divisor is 1.
Find d so that 3d leaves remainder 1 when divided by 20; d=7 works.
Real implementations generate large primes with suitable randomness and impose
additional requirements on exponents and key generation.
The exponent 3 is chosen for teaching, not as a recommended production setting.
-->

---

<!-- _class: diagram compact -->

# 11. RSA, part 2: lock publicly, unlock privately

**Send "2" to the recipient privately: use their public key to turn it into "8".**
**The goal: make recovering the message hard for anyone without the private key.**

![w:940 The recipient shares a public key. The sender encrypts 2 as 8, and the recipient decrypts it using private exponent 7.](images/rsa-public-private-flow_en.svg)

$$
\underbrace{c\equiv m^e\pmod n}_{2^3\bmod55=8}
\qquad
\underbrace{m\equiv c^d\pmod n}_{8^7\bmod55=2}
$$

The padlock is an analogy. This toy is insecure; real encryption uses schemes such as RSA-OAEP.

<!--
Start with the goal: send 2, but do not expose 2 on the communication channel.
The recipient creates the keys and shares only the public key.
The sender transforms 2 into 8; the recipient uses d to recover 2.
This does not mean that decryption without a private key is mathematically impossible.
It is easy for these tiny numbers. Real security requires suitable key sizes, schemes,
and implementations to make unauthorized recovery computationally infeasible.
The padlock analogy explains roles: anyone can close it, but only the recipient has the key.
It is not a literal description of RSA arithmetic and does not describe signatures.
The public key must also be authenticated, for example through certificates.
We consider integer messages 0≤m<n.
8^7=2,097,152=55×38,130+2.
Efficient modular exponentiation avoids constructing huge powers:
8²≡9, 8⁴≡26, and 8⁷≡26×9×8=1872≡2 (mod55).
Fermat's little theorem and the Chinese remainder theorem explain correctness.
Use RSA-OAEP for encryption and RSA-PSS for signatures where appropriate.
Do not describe signing as simply "encrypting with the private key." [5]
-->

---

# 12. RSA: easy to build, hard to reverse

## The key generator

Choose $p,q$, then multiply to obtain $n=pq$.

## The attacker

Given the public value $n$, try to recover $p,q$.

- Multiplication and primality testing can both be done efficiently.
- For sufficiently large, properly generated moduli,<br>**no practical general-purpose classical factoring method is known**.

<!--
Factoring n reveals λ(n), which lets an attacker compute d.
However, general RSA inversion has not been proved equivalent to factoring.
Nor has the classical hardness of factoring itself been proved.
Security also depends on key generation, key size, the scheme, and its implementation.
Not all public-key cryptography uses factoring:
elliptic-curve systems use discrete-logarithm problems, and post-quantum systems
use other foundations, such as lattice problems.
-->

---

<!-- _class: compact -->

# 13. Prime density explains the supply of RSA primes

**PNT explains both how readily we find primes and how many candidates exist.**

$$
\pi(x)\sim\frac{x}{\log x}
\quad\Longrightarrow\quad
\frac{\pi(x)}x\sim\frac1{\log x}.
$$

Among $k$-bit odd integers, roughly $2/(k\log2)$ are prime.
**At 1024 bits: about one prime per 355 random odd candidates.**

There are $2^{1022}$ odd 1024-bit integers, giving an estimated prime count of

$$
\frac{2^{1022}}{355}\approx\boxed{1.27\times10^{305}}.
$$

> **An enormous pool of candidates for RSA's secret factors $p,q$.**

Not a count of private keys. Real keys require additional checks and secure randomness.
These are asymptotic estimates. Testing individual candidates is a separate task; RH is not required.

<!--
Apply PNT at both ends of [2^(k−1),2^k):
(π(2^k)−π(2^(k−1)))/(2^k−2^(k−1)) ∼ 1/(k log2).
For large k, every prime in that interval is odd, so restricting to odd candidates doubles the density.
Under uniform independent sampling, the estimated number of candidates is k log2/2,
about 355 for k=1024. Small-prime sieving and coprimality requirements change practical procedures.
RSA-2048 normally uses two primes of about 1024 bits. Miller-Rabin is an example of a primality test.
Exactly 1024-bit integers lie between 2^1023 and 2^1024; half of them, 2^1022, are odd.
The unrounded estimate is 2^1022/(1024 log2/2)≈1.266×10^305.
This is a count of prime candidates, not a count of RSA-1024 private keys.
An RSA key uses two distinct primes and must meet additional generation requirements.
There is effectively no risk of exhausting the supply across many users and systems.
Abundance alone does not prove security: biased randomness can cause dangerous prime reuse.
RSA key generation does not rely on RH.
-->

---

# 14. Would proving RH break RSA?

| Problem | Question |
|---|---|
| Prime distribution | How many primes are at most $x$? |
| Primality testing | Is this integer prime? |
| Integer factorization | Which primes multiply to give this composite? |

## These are different problems

> **No known result turns RH alone<br>into an efficient way to break RSA.**

<!--
Knowing the density of primes does not identify the factors of a given product.
This is a statement about known implications, not a claim that future proofs could never inspire new algorithms.
Some algorithms are analyzed under the generalized Riemann hypothesis (GRH).
GRH covers more functions and must not be confused with ordinary RH.
AKS gives deterministic polynomial-time primality testing without assuming either RH or GRH.
-->

---

<!-- _class: compact -->

# 15. How to read "encryption has been broken" headlines

**What was broken, under what assumptions, and at what scale?**

| Announcement | What to check |
|---|---|
| A small integer was factored | Does the method scale to real RSA moduli? |
| Quantum resource estimates improved | A hardware demonstration, or a conditional estimate? |
| A key-generation or implementation flaw | Not necessarily a break of RSA's mathematics |
| Another public-key scheme was broken | Which scheme and which parameters? |

Google's 2025 RSA-2048 resource estimate was **not a hardware break**. [6]
NIST urges migration to post-quantum schemes ahead of future threats. [7][8]

**Faster factoring threatens RSA. It does not refute or improve PNT.**

<!--
Sources checked November 30, 2026; this is not an exhaustive news survey.
Shor's algorithm (1994) factors in polynomial time on a sufficiently large fault-tolerant
quantum computer, without RH.
Google's May 2025 estimate was under one million physical qubits and under one week,
with specific hardware and error-correction assumptions. It is not presented as the latest estimate.
NIST's July 2026 account describes current devices at that time as too small and unstable,
while emphasizing the need to prepare. This does not prove that no actor has a hidden capability.
In 2024, NIST standardized ML-KEM for key encapsulation and ML-DSA/SLH-DSA for signatures.
"Harvest now, decrypt later" is a concern.
Breaking an RSA signing key is not the same as decrypting all past TLS traffic.
-->

---

# 16. Takeaways: connected, but not the same problem

$$
\boxed{\text{RH}}
\ \Longrightarrow\
\boxed{\text{strong error bounds}}
\ \Longrightarrow\
\boxed{\text{PNT}}
$$

1. PNT describes the **average**; RH constrains **deviations from it**.
2. RH implies PNT because the **relative error tends to zero**.
3. Keep **counting primes, testing primality, and factoring** separate.

> PNT → prime density → the supply of primes for RSA<br>
> Faster factoring → a threat to RSA

<!--
End of the main presentation. The remaining slides support questions and deeper discussion.
-->

---

<!-- _class: lead -->

# Appendix

## Proof details, further explanations, and references

- **A**: From RH to the error bound
- **B**: The explicit formula and sums over zeros
- **C**: Removing the weights to obtain PNT
- **D**: Frequently asked questions

---

# A.1 Why use $\psi(x)$ instead of $\pi(x)$?

Count prime powers $p^k$ with weight $\log p$:

$$
\psi(x)=\sum_{p^k\le x}\log p=\sum_{n\le x}\Lambda(n),
\qquad
\Lambda(n)=
\begin{cases}
\log p& n=p^k,\ k\ge1,\\
0&\text{otherwise}.
\end{cases}
$$

For $\operatorname{Re}(s)>1$, this gives

$$
-\frac{\zeta'(s)}{\zeta(s)}
=\sum_{n=1}^{\infty}\frac{\Lambda(n)}{n^s}.
$$

**The logarithmic derivative of ζ encodes prime-counting information.**

<!--
For ψ(10), the contributing integers are 2,3,4,5,7,8,9.
Both 4 and 8 contribute log2; 9 contributes log3.
These weights arise naturally by taking the logarithm of the Euler product and differentiating.
-->

---

# A.2 The explicit formula: main term plus fluctuations

Schematically,

$$
\underbrace{\psi(x)}_{\text{prime information}}
\ \approx\
\underbrace{x}_{\text{main term}}
-
\underbrace{\sum_\rho\frac{x^\rho}{\rho}}_{\text{fluctuations from zeros}}.
$$

- The pole at $s=1$ contributes the main term $x$.
- Each nontrivial zero $\rho$ contributes $-x^\rho/\rho$.

**Zeros of ζ describe the error in prime distribution.**
This is schematic; Appendix B gives a precise version and explains the sum. [3]

<!--
Recover ψ from a complex integral that extracts the coefficients.
Shift the contour and collect residues.
The sum over zeros cannot be taken in an arbitrary order.
-->

---

# A.3 Under RH, each amplitude has square-root growth

Write $\rho=\beta+i\gamma$. Then

$$
x^\rho=x^\beta e^{i\gamma\log x},
\qquad |x^\rho|=x^\beta.
$$

Under RH, $\beta=1/2$, so

$$
\left|\frac{x^\rho}{\rho}\right|=\frac{\sqrt{x}}{|\rho|}.
$$

**The real part of a zero controls the power of $x$ in its contribution.**
But there are infinitely many terms: **we must also bound the sum**.

<!--
The imaginary part controls oscillation; the real part controls amplitude growth.
Do not infer a bound for an infinite sum just from a bound for each term.
Pair conjugate zeros to understand the real-valued contributions.
-->

---

# A.4 How do we handle infinitely many zeros?

Truncate at height $T$. A zero-counting estimate gives

$$
\sum_{|\operatorname{Im}\rho|\le T}\frac1{|\rho|}
=O(\log^2T).
$$

Under RH, the truncated sum is $O(\sqrt{x}\log^2T)$.
**Also control the truncation error**, choosing a suitable $T$ of order $x$:

$$
\boxed{\psi(x)=x+O(\sqrt{x}\log^2x)}.
$$

This combines the explicit formula, zero counting, and a remainder bound. [3][4]

<!--
Termwise estimates alone do not control the omitted part.
Appendix B.3 sketches a route through half-integer inputs and monotonicity.
-->

---

<!-- _class: compact -->

# B.1 A precise explicit formula

For $x>1$, take the average of the two one-sided limits at a jump:

$$
\psi_0(x)=\frac{\psi(x-0)+\psi(x+0)}2.
$$

$$
\boxed{
\psi_0(x)=x-\sum_\rho\frac{x^\rho}{\rho}
-\log(2\pi)-\frac12\log(1-x^{-2})
}
$$

- The sum includes all nontrivial zeros, with multiplicity.
- Sum symmetrically over $|\operatorname{Im}\rho|\le T$, then let $T\to\infty$.
- Away from prime powers, $\psi_0(x)=\psi(x)$.
- The last term comes from trivial zeros. **Do not assume absolute convergence.**

<!--
The derivation is not reproduced here. See [3] and standard treatments
of explicit formulas in analytic number theory.
-->

---

# B.2 From counting zeros to a weighted sum

Let $N(T)$ count zeros with $0<\operatorname{Im}\rho\le T$.
Then $N(T)=O(T\log T)$.

Partial summation, treating low-lying zeros separately, gives

$$
\sum_{0<|\operatorname{Im}\rho|\le T}\frac1{|\rho|}
=O(\log^2T).
$$

Under RH,

$$
\left|\sum_{|\operatorname{Im}\rho|\le T}\frac{x^\rho}{\rho}\right|
\le\sqrt{x}\sum_{|\operatorname{Im}\rho|\le T}\frac1{|\rho|}
=O(\sqrt{x}\log^2T).
$$

<!--
Heuristically, ∫(1/t)dN(t)=O(log T+∫(log t)/t dt)=O(log²T).
This bounds a finite truncated sum. A remainder estimate is still needed for ψ itself.
-->

---

# B.3 The remaining step: bound the truncation error

1. First work at half-integer values of $x$.
2. Choose $T$ of order $x$, avoiding zero ordinates.
3. A standard truncated formula bounds the remainder by $O(\log^2x)$.
4. Extend to real $x$ by sandwiching between nearby half-integers.

$$
\boxed{\psi(x)=x+O(\sqrt{x}\log^2x)}
$$

**We use the truncated formula and its remainder bound as known analytic results.**
This is a proof outline, not a full derivation of those tools. [3][4]

---

# C.1 Remove the contribution of higher prime powers

Define

$$
\vartheta(x)=\sum_{p\le x}\log p.
$$

Then

$$
0\le\psi(x)-\vartheta(x)
=\sum_{\substack{p^k\le x\\k\ge2}}\log p
=O(\sqrt{x}\log^2x)=o(x).
$$

Hence

$$
\psi(x)\sim x\quad\Longrightarrow\quad\vartheta(x)\sim x.
$$

<!--
A crude bound is enough: k≥2 forces p≤√x.
There are O(log x) possible exponents, each weight is at most log x,
and the number of possible primes can be bounded crudely by √x.
-->

---

<!-- _class: compact -->

# C.2 Remove the $\log p$ weights by partial summation

For $x\ge2$,

$$
\pi(x)=\frac{\vartheta(x)}{\log x}
+\int_2^x\frac{\vartheta(t)}{t\log^2t}\,dt.
$$

Since $\vartheta(t)\sim t$, the first term is asymptotic to $x/\log x$, while

$$
\text{the integral}
=O\left(\frac{x}{\log^2x}\right)
=o\left(\frac{x}{\log x}\right).
$$

$$
\boxed{\pi(x)\sim\frac{x}{\log x}}
$$

<!--
Keeping the stronger RH error bound through this calculation gives
π(x)=Li(x)+O(√x log x).
-->

---

# D. Frequently asked questions

**If RH is false, does PNT fail?**
No. PNT has already been proved without RH.

**If PNT does not need RH, why does RH matter?**
RH gives much stronger control over **the size of the error**.

**Does PNT prove that RSA is secure?**
No. The supply of primes and computational hardness are different issues.

**Would quantum computers break all cryptography?**
No blanket answer: distinguish public-key, symmetric, and post-quantum schemes.

---

<!-- _class: references -->

# References: mathematics

1. [Clay Mathematics Institute: Riemann's 1859 Manuscript](https://www.claymath.org/collections/riemanns-1859-manuscript/)
   - The paper's subject and its historical link to PNT.
2. [Clay Mathematics Institute: Riemann Hypothesis](https://www.claymath.org/millennium/riemann-hypothesis/)
   - The statement of RH and deviations from average prime distribution.
3. [NIST DLMF §25.16: Mathematical Applications](https://dlmf.nist.gov/25.16)
   - The $\psi$ function, the explicit formula, and error bounds for PNT and RH.
4. [Lee and Nosal: Sharper bounds ... assuming the Riemann Hypothesis](https://arxiv.org/abs/2312.05628)
   - Error bounds for prime-counting functions under RH.

---

<!-- _class: references -->

# References: RSA and quantum computing

5. [NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)
   - Factoring-based key establishment and key generation, including RSA.
6. [Google: Tracking the Cost of Quantum Factoring](https://blog.google/security/tracking-cost-of-quantum-factori/) (2025-05-23)
   - Resource estimates, not a hardware demonstration of breaking RSA-2048.
7. [NIST: Quantum Computers May Put Internet Traffic at Risk ...](https://www.nist.gov/blogs/taking-measure/quantum-computers-may-put-internet-traffic-risk-nist-safeguarding-computers-new) (2026-07-30)
   - The situation at that time and the need to prepare for migration.
8. [NIST: First 3 Finalized Post-Quantum Encryption Standards](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards) (2024-08-13)
   - Standardization of ML-KEM, ML-DSA, and SLH-DSA.

Sources checked November 30, 2026. Recheck news before presenting.
