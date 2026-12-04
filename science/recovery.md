# Exact optimal recovery

This proof applies to the instrument and metrics in the [model](model.md). The key operator is the off-diagonal block between logical $`X`$ sectors after the prescribed readout.

## Logical and gauge registers

For $`x\in\mathbb F_2^n`$, write $`\bar x=x+\mathbf1`$. Both members of a complementary pair have the same recorded outcome. Since $`n`$ is odd, each pair has exactly one even-weight member. Use that member to label a gauge basis. The corresponding decoding unitary sends the even representative to logical $`|0\rangle`$ and its complement to logical $`|1\rangle`$, with the same gauge label. Consequently $`X^{\otimes n}`$ acts as logical $`X`$ on the decoded register.

Write $`c=\cos\theta`$, $`s=\sin\theta`$ and $`f_h(x)=c^{n-|x|}(-ihs)^{|x|}`$. For a logical $`X`$ eigenstate $`|\lambda\rangle`$ of eigenvalue $`\lambda\in\{+1,-1\}`$, the unnormalized gauge vector in sector $`y`$ has amplitude

```math
\psi_{h,\lambda,y}(x)=f_h(x)+\lambda f_h(\bar x)
\qquad (Hx=y,\quad |x|\text{ even}).
```

The first term is real and independent of $`h`$. The second is imaginary and changes sign with $`h`$. Define real vectors $`u_y(x)=f_{+1}(x)`$ and $`v_y(x)=\operatorname{Im} f_{+1}(\bar x)`$. The gauge vector is $`\psi_{h,\lambda,y}=u_y+i h\lambda v_y`$. Its squared norm is

```math
\|u_y\|^2+\|v_y\|^2
=\sum_{Hx=y} c^{2(n-|x|)}s^{2|x|}
=p_y .
```

The logical $`X`$ eigenstates remain orthogonal. Thus this is also the sector probability for every logical input and either sign.

## Trace norm of the sector coherence

Averaging over the hidden sign sends the input coherence $`|+\rangle\langle-|`$ to $`|+\rangle\langle-|\otimes M_y`$ in sector $`y`$, where

```math
M_y=\frac12\sum_{h=\pm1}|\psi_{h,+1,y}\rangle\langle\psi_{h,-1,y}|
   =|u_y\rangle\langle u_y|-|v_y\rangle\langle v_y|.
```

The two eigenvalues on the span, padded with zero when it is one-dimensional, have sum $`\|u_y\|^2-\|v_y\|^2`$ and product $`-\|u_y\|^2\|v_y\|^2+|\langle u_y,v_y\rangle|^2`$. This follows by restricting the difference of rank-one operators to their span. Cauchy–Schwarz makes the product nonpositive, so

```math
\|M_y\|_1
=\sqrt{\bigl(\|u_y\|^2+\|v_y\|^2\bigr)^2-4|\langle u_y,v_y\rangle|^2}.
```

On each even representative the product $`u_y(x)v_y(x)`$ equals $`(-1)^{(n+1)/2}c^n s^n`$. Each coset has $`2^{n-r-1}`$ complementary pairs. Therefore

```math
2|\langle u_y,v_y\rangle|
=2^{n-r}c^ns^n=2^{-r}\sin^n(2\theta)=a,
\qquad \|M_y\|_1=\sqrt{p_y^2-a^2}.
```

This also gives $`p_y\ge a`$ and makes the formula well-defined at zero-probability outcomes. Equivalently, purify the fair sign with a two-dimensional environment. The environment states for the logical $`X`$ eigenstates in a nonzero sector have diagonals $`1/2`$ and conjugate off-diagonals $`\langle\psi_{-1,\lambda,y},\psi_{+1,\lambda,y}\rangle/(2p_y)`$. Their root fidelity is $`\|M_y\|_1/p_y`$ by Uhlmann's theorem. The rank-two calculation evaluates it directly.

## Converse and attaining decoder

For each recorded outcome let $`\mathcal R_y`$ be an arbitrary trace-preserving recovery. Its adjoint is unital and completely positive. For any operator $`A`$, the Schwarz inequality and positivity give $`\|\mathcal R_y^*(A)\|_\infty\le\|A\|_\infty`$. Applying this to $`| -\rangle\langle +|`$ and using trace-norm duality bounds the absolute recovered coherence matrix element in sector $`y`$ by $`\|M_y\|_1`$. Each of the two corresponding diagonal matrix elements is at most $`p_y`$, the trace of the diagonal block. Expanding the Bell overlap in the logical $`X`$ basis therefore gives

```math
1-e_{\mathrm{Bell}}(\mathcal R\circ\mathcal N_H)
\le \frac14\sum_y\left(2p_y+2\|M_y\|_1\right).
```

For equality, measure the gauge with the negative spectral projector of $`M_y`$ and its complement. Apply logical $`X`$ on the negative outcome, then discard the gauge. This corrects the sign of the off-diagonal contribution without changing the two logical $`X`$ populations. The resulting logical channel is

```math
\mathcal C=(1-e)\,\mathrm{id}+e\,\mathcal X,
\qquad
e=\frac{1-\sum_y\|M_y\|_1}{2},
\qquad \mathcal X(\rho)=X\rho X.
```

The Bell projection lower bounds the trace distance between the recovered Bell state and the target Bell state by the Bell infidelity. This trace distance is itself at most the half-diamond error. The attained channel has half-diamond error exactly $`e`$, since $`\mathcal X`$ and the identity take $`|0\rangle`$ to orthogonal outputs. Thus the same recovery optimizes both metrics.

The final two-outcome gauge measurement can use the full residual block and depends on the recorded syndrome. The optimality statement concerns the prescribed initial parity measurement. It gives no bound on general strategies that replace that instrument by a different measurement.

## Bounded-width implementation for block layouts

A linear count of ideal bounded-width gates follows for disjoint fixed-size check blocks and for pair-check graphs of arbitrary component size. In the first case, each local post-readout state has fixed dimension. In the second, choose a spanning tree in each component. A measured relative pattern fixes the data string there up to complement. CNOTs from a designated leader to the other sites isolate that pattern in the other sites and leave one active qubit per component. The known pattern bits can be cleared with single-qubit gates. These gates use $`O(n)`$ operations under an all-to-all connectivity assumption.

In either case, after this preparation the conditional signal lives in the span of four product vectors. They are indexed by the sign $`h`$ and the original computational input bit $`b`$, and arise from the unnormalized vectors $`P_y U_h|b^n\rangle`$. Each factor is available from a finite-dimensional calculation on one check block or by the two amplitudes of a complementary pair in a graph component.

To compress, process the active blocks in order with a two-qubit register. At each step, the four candidate states on this register and the next block span a space of dimension at most four. Choose a local unitary mapping that span into the two-qubit register tensored with a fixed zero state, then release the inactive block. One way to construct this unitary is to orthonormalize the four joint vectors on their span and extend both the input and output bases. The process preserves all their inner products and hence also their superpositions and reference correlations. It takes one constant-width unitary per block.

The terminal two-qubit register retains the full conditional signal. Its span is unitarily equivalent to the logical qubit tensored with the at-most-two-dimensional gauge span of $`u_y,v_y`$. The attaining operation can therefore be implemented by a constant-width decoding unitary and the spectral measurement above. The preparation and compression charge $`O(n)`$ ideal bounded-width operations plus the ordinary checks. Each row of weight $`w`$ can be extracted using $`w`$ CNOT gates and a measured ancilla. The readout outcomes and the final one-bit correction are classical resources.

As a sufficient precision bound, if every ideal unitary in the receiver is approximated with operator-norm error at most $`\delta`$ uniformly over outcomes, the additional half-diamond error is at most the number of such gates times $`\delta`$. This follows by telescoping compositions of channels. The ideal exponent in a fixed layout is preserved if this additional error scales at least as fast as the ideal error. The count concerns ideal gate operations and gives no hardware fault tolerance, finite gate-set synthesis cost, or classical conditioning guarantee.
