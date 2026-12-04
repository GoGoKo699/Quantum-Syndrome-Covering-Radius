# Independent bit flips and common coherent drift

Keep the [fixed repetition encoding and even parity checks](model.md). Add independent unobserved Pauli X flips of probability q on every site. The flips commute with the rotations. Take $`\theta\in[0,\pi/4]`$ and $`q\in[0,1/2]`$.

## Optimal recovery as binary discrimination

Let $`\rho_0`$ and $`\rho_1`$ be the noisy output states for the two computational-basis codewords. Write $`\mathcal D_H`$ for pinching in the ordinary check sectors.

```math
\tau_h=e^{-ih\theta X}\mathrm{diag}(1-q,q)e^{ih\theta X},
\qquad
\rho_0=\tfrac12(\tau_+^{\otimes n}+\tau_-^{\otimes n}),
\qquad
\rho_1=X^{\otimes n}\rho_0 X^{\otimes n}.
```

The optimum Bell-state infidelity and optimum half-diamond error both equal the equiprobable Helstrom error of the two pinched codeword states.

```math
\varepsilon_H(\theta,q)=\frac12-\frac14\bigl\|\mathcal D_H(\rho_0-\rho_1)\bigr\|_1.
```

Use the even-weight member of every complementary pair as the gauge label, as in the [ideal recovery](recovery.md). Each noise Kraus operator commutes with the global X. In the decoded logical X eigenbasis its branch vectors have the form a+b and a−b. Here a collects even output amplitudes for input zero and b collects odd amplitudes indexed by their complements. Applying global Z to a branch on input zero reverses h and contributes the scalar parity sign of the flip word. Averaging the two signs cancels the cross terms between a and b. The logical coherence operator in each recorded sector is therefore the even-parity block of the pinched codeword difference. Global X exchanges physical parities, preserves the ordinary syndrome, and changes the sign of the codeword difference. The total trace norm of the pinched difference is twice the sum of the trace norms of the coherence operators.

The branchwise trace norm converse and spectral-sign recovery from the ideal model still apply. The recovery attains the bound with a logical Pauli-X channel. In this construction the decoder measures its gauge and applies the indicated logical X while preserving the unknown logical state.

## Bounds at any odd length

Let $`T_n(p)`$ be the upper binomial tail strictly above n/2.

```math
p_{\mathrm{eff}}=q+(1-2q)\sin^2\theta.
```

```math
\max\{\varepsilon_H(\theta,0),T_n(q)\}
\le \varepsilon_H(\theta,q)
\le \min\{\varepsilon_H(\theta,0)+1-(1-q)^n,\ T_n(p_{\mathrm{eff}})\}.
```

A receiver with the ideal partial record can simulate the extra flips by applying them to the residual state and adding the syndrome of the flip word to the recorded outcome. A receiver with the full output of the independent-flip channel can simulate the mixed experiment by applying the random common rotation and then measuring the prescribed checks. The independent-flip-only optimum is classical majority by the discrimination reduction. These simulations give the lower bounds. Reusing the ideal decoder and charging every trial with an added flip as a failure gives the first upper bound. Measuring all remaining ordinary checks and applying majority gives the second.

At fixed n and H the bounds match at order $`q^{(n+1)/2}`$ for q at least a fixed positive multiple of the squared angle. They preserve the pure-drift exponent for q of order the pure-drift error or smaller. The bounds leave the general-length intermediate regime open.

## Exact crossover at three sites

Write $`\kappa_H`$ for the restored logical coherence.

```math
v=1-2q,\quad b=q(1-q),\quad t=\sin^2\theta\cos^2\theta,\quad
d=\cos(2\theta),\quad \varepsilon_H=\frac{1-\kappa_H}{2}.
```

All nonzero rank-one checks are equivalent by permuting the three sites.

| Ordinary check rank | Exact restored coherence |
| --- | --- |
| Zero | $`dv(2b+\sqrt{1+4tv^2+16t^2v^4})`$ |
| One | $`dv(2b+2tv^2+\sqrt{1+4t^2v^4})`$ |
| Two | $`dv(2b+2tv^2+1)`$ |

For zero ordinary readout, the joint small-noise expansion is

```math
\varepsilon_0(\theta,q)=16t^3+6qt+3q^2
 +O(t^4+qt^2+q^2t+q^3).
```

The error has order $`\theta^6+q\theta^2+q^2`$. The $`\theta^6`$ scaling survives for $`q=O(\theta^4)`$. In the window $`\theta^4\ll q\ll\theta^2`$, the leading error has order $`q\theta^2`$. For q at least a fixed positive multiple of the squared angle, the leading order is $`q^2`$. Both nonzero readout ranks have error of order $`(\theta^2+q)^2`$, so the zero-readout order advantage persists throughout $`q=o(\theta^2)`$.

To derive the table, let J be the all-ones matrix on the four even-weight gauge labels and P the projection onto the zero label. At q=0 the two signed rotations give the unpinched coherence operator $`d(P-tJ)`$. Each independent flip translates the gauge label and multiplies the coherence operator by the parity sign of the flip word. The combined signed weights are $`(1-q)^3-q^3`$ at zero and $`-q(1-q)v`$ at each of the three nonzero labels. Their difference is v and their total is $`v^3`$, which gives

```math
M=dv(P-bI-tv^2J).
```

For rank zero, the two directions supported on the nonzero labels and orthogonal to their uniform sum each have scaled eigenvalue $`-b`$. In the remaining two-dimensional block the eigenvalues have opposite signs, permitting zero at degeneracies. Their separation is the first radical in the table. For rank one, pinching leaves two blocks of size two. The block containing zero gives the second radical. The other block is negative semidefinite and its scaled absolute trace is $`2b+2tv^2`$. Rank two keeps only the diagonal. At $`dv=0`$ the unscaled coherence is zero for every rank. Taylor expansion at q=t=0 gives the stated joint law.

The [verifier](../verification/README.md) constructs the physical codeword states directly and diagonalizes their pinched difference. The crossover is for a single ideal round with calibrated angle and flip probability.
