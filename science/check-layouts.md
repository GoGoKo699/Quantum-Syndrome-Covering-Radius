# Covering radius and check selection

The [recovery theorem](recovery.md) expresses the exact logical error in terms of the Bernoulli masses of the measured cosets. For fixed code and fixed check layout, the least likely cosets at small angle determine the exponent.

## Sharp exponent and coefficient

Define the minimum weight and its multiplicity in each coset by

```math
d_y=\min_{Hx=y}|x|,
\qquad m_y=\#\{x:Hx=y,\ |x|=d_y\}.
```

The covering radius of $`\ker H`$ is $`R=\max_y d_y`$: the distance from any $`x`$ to the kernel depends only on $`Hx`$ and is the minimum weight in that coset. Because every coset contains complementary pairs and $`n`$ is odd, $`d_y\le(n-1)/2`$. At fixed $`n,H`$,

```math
p_y=m_y\theta^{2d_y}\bigl(1+O(\theta^2)\bigr),
\qquad a=2^{n-r}\theta^n\bigl(1+O(\theta^2)\bigr).
```

In particular $`a/p_y=O(\theta)`$ uniformly over this finite set of cosets. Rationalizing the square root gives the exact contribution of a nonzero sector and its expansion,

```math
\frac{p_y-\sqrt{p_y^2-a^2}}2
=\frac{a^2}{2\bigl(p_y+\sqrt{p_y^2-a^2}\bigr)}
=\frac{4^{n-r-1}}{m_y}\theta^{2n-2d_y}\bigl(1+O(\theta^2)\bigr).
```

The optimal error consequently has the sharp law

```math
e(\theta)=4^{n-r-1}
\left(\sum_{y:\,d_y=R}\frac1{m_y}\right)
\theta^{2n-2R}\bigl(1+O(\theta^2)\bigr).
```

This order of limits fixes the block size. In particular the coefficient need not be uniform in a code family.

With zero checks, $`R=0`$ and the exponent is $`2n`$. With a full rank-$`(n-1)`$ stabilizer syndrome, each coset contains exactly one complementary pair with masses $`q_x`$ and $`q_{\bar x}`$. In this case $`a^2=4q_xq_{\bar x}`$, so the sector contributes $`\min(q_x,q_{\bar x})`$. For $`\theta\le\pi/4`$ their sum is the ordinary Bernoulli majority tail $`\Pr(|E|\gt n/2)`$. Its exponent is $`n+1`$.

## Adding an independent check

At any fixed $`0\lt\theta\lt\pi/4`$, imposing one additional independent ordinary check strictly increases the optimal error. Split a syndrome mass $`p_y`$ into the two refined masses $`p_{y,0}`$ and $`p_{y,1}`$. The refined value of $`a`$ is $`a/2`$. Strict concavity of $`x\mapsto\sqrt{x^2-(a/2)^2}`$ on its domain gives

```math
\sqrt{p_{y,0}^2-(a/2)^2}+\sqrt{p_{y,1}^2-(a/2)^2}
\le\sqrt{p_y^2-a^2},
```

with equality only for equal refined masses. A check of nonzero weight $`w`$ has unconditional parity expectation $`(1-2\sin^2\theta)^w\gt0`$ under the Bernoulli law. Thus at least one syndrome splits unequally, and the recovered coherence strictly decreases. The result compares a layout with its refinement. Among layouts of equal rank the covering radius and coset multiplicities distinguish their small-angle behavior.

## Pair-check geometry

For checks of the form $`Z_iZ_j`$, draw an edge for each measured pair. Cycles contribute dependent outcomes. The kernel consists of bit strings that are constant on each connected component, so a coset contains the observed relative pattern and its complement independently within each component. If the component sizes are $`b_1,\ldots,b_k`$, including isolated sites, this gives

```math
r=n-k,
\qquad R=\sum_{j=1}^k\left\lfloor\frac{b_j}{2}\right\rfloor,
\qquad 2n-2R=n+\#\{j:b_j\text{ odd}\}.
```

For the lower bound on $`R`$, in every component choose a relative pattern of weight $`\lfloor b_j/2\rfloor`$. Their concatenation has coset distance equal to the sum. In the other direction, each component's relative pattern can be complemented to weight at most $`\lfloor b_j/2\rfloor`$.

| Checks on five qubits | Component sizes | Rank | Covering radius | Logical-error exponent |
|---|---|---:|---:|---:|
| None | $`1,1,1,1,1`$ | 0 | 0 | 10 |
| $`Z_1Z_2`$ and $`Z_2Z_3`$ | $`3,1,1`$ | 2 | 1 | 8 |
| $`Z_1Z_2`$ and $`Z_3Z_4`$ | $`2,2,1`$ | 2 | 2 | 6 |
| All adjacent pairs | $`5`$ | 4 | 2 | 6 |

At a fixed pair-check rank $`r`$, the smallest covering radius is $`\lceil r/2\rceil`$. Indeed, each component contributes at least $`(b_j-1)/2`$, and a single component of size $`r+1`$ with all other sites isolated attains the rounded bound.

## Higher-weight checks

For a rank-$`r`$ matrix with positive rank, radius one holds exactly when every nonzero $`r`$-bit syndrome occurs as a column. This is the requirement that each nonzero coset has a weight-one representative. More generally, counting all errors of weight at most the covering radius gives the necessary bound

```math
2^r\le\sum_{j=0}^{R}\binom{n}{j}.
```

For $`r\ge2`$ and odd $`n\ge 2^r-1`$, take the matrix whose columns are all nonzero vectors of length $`r`$ once each, followed by zeros if needed. The rank is $`r`$ and every row has weight $`2^{r-1}`$, which is even. This Hamming check matrix has radius one and gives exponent $`2n-2`$, the largest attainable with any strictly positive rank.

A family with fixed check weight uses an odd number $`B`$ of disjoint seven-site Hamming blocks. Each block has three independent weight-four checks and radius one. The block-diagonal matrix has $`n=7B`$, rank $`3B`$ and radius $`B`$, because each coset's minimum weight is the sum of its block minima. It gives exponent $`12B`$. Pair checks at the same rank obey $`R\ge\lceil3B/2\rceil`$, yielding a strictly smaller exponent. The comparison matches the number of independent classical outcomes. The four-site support changes the check extraction operations, which are counted separately in the [implementation](recovery.md#bounded-width-implementation-for-block-layouts).
