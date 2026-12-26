# A conditional disproof of Erdős’s conjecture on the multiplicity of kσ(k) (Erdős problem 1060)

**Brian Yu · 25 December 2026**

[Read the six-page paper](paper/erdos-1060.pdf) · [LaTeX source](paper/main.tex) · [Exact certificate](certificate.py) · [Lean proof](https://github.com/spiderduckpig/erdos-1060-lean/blob/d2d6ae887e6930d9115d6980ce1487f8b807c705/Solution.lean)

**Conditional on one instance of the Bateman–Horn conjecture.**

The prime-counting hypothesis remains open. The [Lean proof](https://github.com/spiderduckpig/erdos-1060-lean/tree/d2d6ae887e6930d9115d6980ce1487f8b807c705) of the main theorem and both variants passed [independent kernel checks](https://github.com/spiderduckpig/erdos-1060-lean/actions/runs/51865092137). The two primitive-pair corollaries are proved in Section 5 of the paper and are outside the Lean theorem.

Write $\sigma(k)=\sum_{d\mid k}d$ and $H(k)=k\sigma(k)$. Let $f(n)$ count the positive integers $k$ satisfying $H(k)=n$. All logarithms are natural. [Erdős problem 1060](https://www.erdosproblems.com/1060) asks whether, for every $\varepsilon\gt 0$ and every sufficiently large $n$,

$$
f(n)\le \exp\left(\varepsilon\frac{\log n}{\log\log n}\right).
$$

The stronger question asks for an upper bound by a fixed power of $\log n$.

**Theorem.** Assume [Bateman–Horn](https://arxiv.org/abs/1807.08899) for the single admissible tuple of 60 integer polynomials constructed below. Then

$$
\limsup_{n\to\infty,\ f(n)\ge 1}
\frac{\log f(n)\log\log n}{\log n}
\ \ge\ \frac{\log 2}{248}.
$$

Thus both proposed bounds fail under this hypothesis. In fact, if at least $X^\eta$ positive integers $s\le X$ give simultaneous prime values for arbitrarily large $X$, with $\eta\gt 0$ fixed, the lower bound becomes $\eta\log 2/248$. Infinitely many such $s$ alone imply that $f$ is unbounded.

**Idea of the proof.** Each successful parameter gives two integers $U_s,V_s$ with different prime exponents. The key is to make the ratio $H(U_s)/H(V_s)$ independent of $s$. It can differ from one. For instance, two parameters with disjoint prime supports give $H(U_sV_t)=H(V_sU_t)$. With $m$ such parameters, keeping the number of $U$ choices fixed gives a binomial coefficient counting distinct solutions. The cost per parameter is at most $248\log X+O(1)$ in the logarithm of the target.

The polynomial identities and local checks are unconditional. The [exact certificate](certificate.py) and [offset](offset.txt) reproduce the finite calculations.

## Two arrays of prime powers

Use an integer parameter $w$ and put $t=2w$. We give 60 candidate prime polynomials with rational coefficients. Each will have integral coefficients on one fixed arithmetic progression of $w$. Assume initially that their values are distinct primes.

The two blocks use $L=L_0=47288$ and $L=L_1=110648$, respectively. Put $\Delta=L_1-L_0=63360$. In a block write

$$
 x=\frac{t^2+t+L}{2},\qquad y=\frac{t^2-t+L}{2},\qquad
 E(X)=X^2-X+1,\quad G(X)=X^4+X^3+X^2+X+1 .
$$

The first eight candidates are

$$
 \begin{gathered}
 x,\ y,\quad v=(E(x)+1)/2,\quad G(x)/11,\quad G(y)/11,\\
 u=E(x),\quad j=(E(x)+3)/(L-4),\quad z=E(y)/(L-1).
 \end{gathered}
$$

To specify six further candidates use the table in the given order.

| $a$ | $b$ | $d_x$ | $d_y$ |
|---:|---:|---:|---:|
| 1 | 1 | 326 | 254 |
| −2 | 3 | 243 | 397 |
| 3 | 4 | 186 | 66 |

For each row take $p=x,y$ in that order, $e=1,-1$ respectively, and $d=d_p$ from the table. Write

$$
 R(X)=X^2+aX+b,\qquad c=\frac{d^4+(4L-1+4a)d^2+4a^2-16b}{16}.
$$

Each $c$ is a positive integer. The six further candidates are $R(p)/c$ for these six choices. Form

$$
 A_L=x^5 y^5 v\cdot \frac{G(x)}{11}\frac{G(y)}{11},\qquad
 B_L=x^4 y^4 u j z \prod_{R,p}\frac{R(p)}{c}.
$$

Define a list $F_{L,i}$ of sixteen monic quadratics in $t$. The first four are

$$
 2(x+1),\quad 2(y+1),\quad 2(x+t+1),\quad 2(y-t+1).
$$

For the last twelve, loop through the six choices above, appending for $h=-1,+1$ in that order the two factors

$$
 t^2+(e+h d)t+L+a+(d^2+h e d)/2 .
$$

Direct expansion shows that their product for a given $R,p$ is $4(R(p)+c)$. In particular $F_{L_1,i}=F_{L_0,i}+\Delta$ for every $i$.

Put $\epsilon_i=1$ for $i=1,2$ and $-1$ for the other fourteen. The exact block identity is

$$
 \frac{H(A_L)}{H(B_L)}=C_L^2\prod_i F_{L,i}^{\epsilon_i},
 \qquad C_L=\frac{(L-4)(L-1)}{2\cdot11^2}\prod_{R,p}2c.
$$

Indeed $\sigma(p^5)=(p+1)(p^2+p+1)E(p)$, $\sigma(p^4)=G(p)$, and

$$
 u+1=2v,\quad v+1=(L-4)j/2,\quad j+1=\frac{y(x+t+1)}{L-4},
 \quad z+1=\frac{x(y-t+1)}{L-1}.
$$

In particular,

$$
 \frac{xyE(x)E(y)H(v)}{H(u)H(j)H(z)}
 =\frac{(L-4)^2(L-1)^2}{4(x+t+1)(y-t+1)}.
$$

Multiplying by $(x+1)(y+1)$ accounts for the first four quadratics with the specified signs. For each $p=x,y$ the factor $H(G(p)/11)/G(p)$ equals $(G(p)+11)/11^2$. This supplies two of the three factors $R(p)$, and $\sigma(p^5)$ supplies $p^2+p+1$. To finish, use

$$
 G(X)+11=(X^2-2X+3)(X^2+3X+4),\qquad
 \frac{R(p)}{H(R(p)/c)}=\frac{c^2}{R(p)+c}.
$$

Here and in the next identity evaluating $H$ at a prime candidate uses the assumed primality.

## Cancelling all the residual factors

Use the following fixed integers $\lambda_i$, listed against the linear coefficients of the quadratics in the order above.

| i | Linear coefficient | $\lambda_i$ |
|---:|---:|---:|
| 1 | 1 | 7374909860 |
| 2 | −1 | 1597960 |
| 3 | 3 | 14984845798288960 |
| 4 | −3 | 1056494390449660 |
| 5 | −325 | 7891316493053200231982942 |
| 6 | 327 | 321027845688060 |
| 7 | −255 | 230272480137008832492 |
| 8 | 253 | 7774070 |
| 9 | −242 | 451505522047374859853943 |
| 10 | 244 | 6939936 |
| 11 | −398 | 212623009726919 |
| 12 | 396 | 26927203987728 |
| 13 | −185 | 91148041259628626773826 |
| 14 | 187 | 110336 |
| 15 | −67 | 397147502904028909216 |
| 16 | 65 | 739046354 |

Set $\mu_i=\lambda_i-\Delta\gt 0$. The remaining 32 prime candidates are

$$
 P_i=F_{L_0,i}/\lambda_i,\qquad Q_i=F_{L_1,i}/\mu_i.
$$

Their shifted numerators are identical, $F_{L_0,i}+\lambda_i=F_{L_1,i}+\mu_i$. Therefore

$$
 \frac{H(P_i)}{H(Q_i)}
 =\frac{\mu_i^2}{\lambda_i^2}\frac{F_{L_0,i}}{F_{L_1,i}}.
$$

Form the final two integers

$$
 U=A_{L_0}B_{L_1}\cdot Q_1 Q_2\prod_{i=3}^{16} P_i,\qquad
 V=B_{L_0}A_{L_1}\cdot P_1 P_2\prod_{i=3}^{16} Q_i.
$$

Combining the ratios gives

$$
 \boxed{\displaystyle\frac{H(U)}{H(V)}
  =\left(\frac{C_{L_0}}{C_{L_1}}
          \prod_{i=1}^{16}(\lambda_i/\mu_i)^{\epsilon_i}\right)^2.}
$$

The right side is constant in $w$. The prime $x$ in the first block occurs to exponent 5 in $U$ and 4 in $V$. Both $U$ and $V$ have degree 124 in $w$. Each block has degrees 40 and 52, and the 16 additional factors on each side have degree two.

## Exact verification of admissibility

Run [certificate.py](certificate.py) with [offset.txt](offset.txt) in the same directory. The script uses only the Python standard library and exact integer and rational arithmetic.

```sh
uv run --managed-python certificate.py
```

With a compatible uv-managed Python already installed, add `--offline` after `run`. The check needs no factorizations of the large auxiliary constants.

For each candidate $N(w)/D$ use the numerator and denominator as given above, with $x,y$ written as integer polynomials in $w$. Let

$$
 M=184!\cdot \mathrm{lcm}(D_1,\ldots,D_{60})^2,\quad
 w=w_0+M s ,
$$

where $w_0$ is the 824-digit integer in [offset.txt](offset.txt). The following finite checks suffice.

* The 60 numerator polynomials divided by their positive contents are distinct, with positive leading coefficients, and each content divides its denominator $D$. Their degrees sum to 184. Each primitive polynomial has an irreducible reduction of unchanged degree modulo a prime at most 31. One verifies the reductions by taking polynomial gcds with $X^{p^j}-X$ for $1\le j\le\lfloor\deg N/2\rfloor$. A reducible polynomial would have a factor detected by one such gcd.
* For every candidate, $D\mid N(w_0)$ and $\gcd(N(w_0)/D,M)=1$. In fact $M/D$ is divisible by every prime dividing $M$. Thus the substituted polynomials are integral, and at every prime dividing $M$ their nonconstant coefficients vanish modulo that prime while the constants are units. At any other prime the affine substitution is invertible and every polynomial is nonzero modulo the prime. The sum of degrees is 184, less than the prime. Some residue therefore makes all values units.
* The formal prime-power identity is also checked directly at $w=0,\dots,248$ using $H(p^a)=p^a(1+\cdots+p^a)$ as a polynomial. Both sides after multiplying by the constant ratio and clearing denominators have degree at most 248. Agreement at 249 distinct points proves the identity without requiring primality at those points.

Irreducibility over the rationals is preserved by the invertible affine substitution, and the primitive numerator checks exclude proportional pairs. This verifies the Bateman–Horn hypotheses for one fixed tuple. The modulus $M$ has 1136 digits. The integer parameters and local witness are explicit, so selecting them requires no conjecture.

## From prime values to many solutions

Suppose that for some $\eta\gt 0$ and arbitrarily large $X$ at least $X^\eta$ integers $1\le s\le X$ make all sixty substituted polynomials prime. Discard finitely many $s$ so that the candidates are strictly increasing and pairwise distinct at each $s$. From the others one can retain $m\gg X^\eta$ with disjoint sets of prime values. Indeed any chosen $s$ conflicts with at most $60^2$ others, by the strict increase of each individual polynomial.

Let $\rho$ denote the constant value of $H(U_s)/H(V_s)$ and let $S$ be the retained set. For each subset $T\subset S$ of size $\lfloor m/2\rfloor$, put

$$
 k_T=\prod_{s\in T} U_s\prod_{s\in S\setminus T} V_s.
$$

The factors at different indices are coprime. Multiplicativity gives

$$
 H(k_T)=\rho^{\lfloor m/2\rfloor}\prod_{s\in S}H(V_s)=n,
$$

independently of $T$. The exponents at the first $x$ of each index recover $T$, so $f(n)\ge\binom{m}{\lfloor m/2\rfloor}\ge 2^m/(m+1)$. Each formal $H$ expression has degree 248 in $s$, since the progression is fixed. Consequently

$$
 \begin{aligned}
 \log f(n)&\ge m\log 2-O(\log m),\\
 \log n&\le m(248\log X+O(1)),\\
 \log\log n&\ge\log m-O(1)\ge\eta\log X-O(1).
 \end{aligned}
$$

Here $n\ge f(n)$ since every preimage divides $n$. Thus $n$ is unbounded and the limsup is at least $\eta\log2/248$. The Bateman–Horn asymptotic predicts $\gg X/(\log X)^{60}$ such $s$, allowing every $\eta\lt 1$. This proves the conditional theorem. Even infinitude alone gives arbitrarily large $m$ and unbounded $f$ by the same disjoint selection and constant-ratio argument.

## Primitive pairs

The construction also gives primitive pairs in the sense of Moser, as defined in [Noppakaew and Pongsriiam, Example 7](https://cs.uwaterloo.ca/journals/JIS/VOL26/Pongsriiam/pong43.pdf). Here a pair is primitive if dividing both inputs by any common divisor greater than one destroys the equality. The familiar Mersenne-prime conditional construction uses powers of 2. In the present implication all input primes can be required to exceed any prescribed bound.

Take an even number $m$ of indices with disjoint prime supports, and pair every choice using $U$ at exactly half the indices with its complementary choice. Each common prime factor $p$ of the two products has exponents 5 and 4 in some order, because the only common bases inside a block are $x$ and $y$. The value $g_p=(p^4+p^3+p^2+p+1)/11$ is one of the prime candidates. If a common divisor greater than one divides both products, let $p$ be the largest prime in that divisor. In the quotient of the two $H$ values, changing the exponents at $p$ from 5 and 4 to $5-j,4-j$, with $1\le j\le4$, introduces a nonzero valuation at $g_p$. Indeed $\sigma(p^4)=11g_p$ occurs on only the original side with exponent 4, except when $j=1$, in which case it also occurs on the opposite side after the reduction and the effect doubles. All prime factors of $\sigma(q^a)$ for $a=0,1,2,3,5$ and $q\le p$ are at most $p^2+p+1\lt g_p$ for large $p$, by the elementary factorizations. The primes $g_q$ for all other changed bases are distinct from $g_p$. Hence no cancellation is possible. For this $n$ there are therefore at least $\tfrac12\binom{m}{m/2}$ unordered primitive pairs.

**Counting by input size.** Under the same Bateman–Horn lower bound, there are at least a constant times $N^{1/124}/(\log N)^{120}$ primitive pairs $a\lt b\le N$. Indeed, choose $m\gg X/(\log X)^{60}$ successful parameters up to $X$ with disjoint prime supports. Every two give a primitive pair $\{U_sV_t,V_sU_t\}$, whose combined support identifies those two parameters. Each input is at most $CX^{248}$ for a fixed $C$. Taking $X=\lfloor(N/C)^{1/248}\rfloor$ gives the claim. We can exclude any fixed finite set of primes from both inputs by dropping a fixed initial interval.

[Jandhyala, Theorem 1](https://hexagonmath.org/abs/2612.07858v1) gives an unconditional upper bound for a larger class of pairs.

## Related work

The [two-cycle argument in the cubres archive](https://github.com/cubres/erdos-1060-research/blob/c039361f47e67e10a4672e7259e03868ed093cce/research/erdos1060_audit_20260907/inputs/erdos1060_handoff/source/chapters/bh.tex) applies Bateman–Horn to $t^2+1$ and $t^2+t+1$. It explicitly distinguishes the cost of recording cycles in a graph from the number of solutions. Here the cancellation of all parameter-dependent factors in the ratio makes it possible to count actual preimages of a single target.

[Scott Duke Kominers, Remark 4.2](https://scottkom.com/assets/articles/Kominers_ksigmak.pdf) describes Mąkowski’s construction, which would give unbounded multiplicity if there are infinitely many Mersenne primes. See also R. K. Guy, *Unsolved Problems in Number Theory*, 3rd ed., B11, and [Noppakaew and Pongsriiam (2023), Example 7 and Theorem 12](https://cs.uwaterloo.ca/journals/JIS/VOL26/Pongsriiam/pong43.pdf) for primitive pairs and injectivity on squarefree inputs.

On the upper-bound side, [Javi Lopez (23 December 2026), Theorem 1](https://github.com/Javilop/erdos-1060-divisor-fibers/blob/main/paper.pdf) gives the coefficient $0.249+o(1)$ multiplying $\log n/\log\log n$ in the exponent. The conditional lower bound here is compatible with that estimate.

## Citation and license

Brian Yu, *A conditional disproof of Erdős’s conjecture on the multiplicity of kσ(k) (Erdős problem 1060)*, 2026. [BibTeX](paper/cite.bib)

The manuscript PDF and LaTeX source are distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
