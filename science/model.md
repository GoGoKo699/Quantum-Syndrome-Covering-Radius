# Fixed repetition encoding and partial syndrome readout

An ordinary stabilizer measurement leaves a quantum state as well as a classical outcome. Under a spatially common coherent drift of hidden sign, which checks can be read before recovery without sacrificing the protection supplied by the residual quantum state?

## Encoding, drift and measured checks

Fix odd $`n\ge 1`$ and the repetition isometry $`V`$ from one logical qubit to $`n`$ physical qubits. It maps $`|0\rangle`$ to $`|0^n\rangle`$ and $`|1\rangle`$ to $`|1^n\rangle`$. One fair sign $`h\in\{+1,-1\}`$ is drawn for the entire block and hidden from the decoder. The physical operation is

```math
U_h=\bigotimes_{j=1}^n\exp(-ih\theta X_j),
\qquad 0\le\theta\le\pi/4 .
```

The magnitude $`\theta`$ and the sign distribution are known. The encoded qubit may be entangled with an arbitrary reference system. The decoder receives no auxiliary probe of $`h`$ and acts only after the designated parity measurements.

Let $`H\in\mathbb F_2^{r\times n}`$ have rank $`r`$ and satisfy $`H\mathbf1=0`$, where $`\mathbf1`$ has all entries equal to one. Each row $`b`$ is the support of a measured $`Z^b`$ stabilizer. The outcome $`y`$ corresponds to the projector

```math
P_y=\sum_{x\,:,Hx=y}|x\rangle\langle x|.
```

This is an ideal projective instrument. It records $`y`$ irreversibly and preserves amplitudes inside that sector. The decoder receives $`y`$ and the full post-measurement quantum state. A redundant list of commuting checks implements the same instrument as a basis of its row span, with dependent outcomes determined by the basis outcomes. Rank zero leaves the entire block unmeasured.

The averaged instrument on the logical input is the channel

```math
\mathcal N_H(\rho)=\frac12\sum_{y,h}|y\rangle\langle y|
  \otimes P_yU_hV\rho V^\dagger U_h^\dagger P_y.
```

A decoder $`\mathcal R`$ may apply any trace-preserving quantum operation conditioned on the outcome. All trials contribute to the score.

## Error metrics

The target channel on the output qubit is the identity. Write $`\Phi`$ for the normalized Bell projector on a qubit and its reference. The Bell entanglement infidelity and normalized diamond error are

```math
e_{\mathrm{Bell}}(\mathcal C)
  =1-\operatorname{Tr}\bigl[\Phi(\mathrm{id}\otimes\mathcal C)(\Phi)\bigr],
\qquad
e_\diamond(\mathcal C)=\frac12\|\mathcal C-\mathrm{id}\|_\diamond ,
\qquad \mathcal C=\mathcal R\circ\mathcal N_H.
```

Both optimizations allow arbitrary deterministic recovery. The exact result supplies one decoder attaining both minima.

## Exact result

Let $`E`$ be a vector of independent bits of probability $`\sin^2\theta`$, let $`p_y=\Pr(HE=y)`$, and set $`a=2^{-r}\sin^n(2\theta)`$. The optimal errors are

```math
\min_{\mathcal R} e_{\mathrm{Bell}}(\mathcal R\circ\mathcal N_H)
=\min_{\mathcal R} e_\diamond(\mathcal R\circ\mathcal N_H)
=\frac12\sum_y\bigl(p_y-\sqrt{p_y^2-a^2}\bigr).
```

The random vector $`E`$ describes the sector probabilities. The residual quantum coherence determines the attainable recovery in each sector.

For fixed $`n,H`$, put $`d_y=\min_{Hx=y}|x|`$ and let $`R=\max_y d_y`$ be the covering radius of $`\ker H`$. The optimal error has exponent $`2n-2R`$ as $`\theta\to0`$. This limit keeps the code and the ideal readout instrument fixed.

Read the [exact recovery proof](recovery.md) for the attaining operation, then [check layouts](check-layouts.md) for the leading coefficient and matched-rank examples.
