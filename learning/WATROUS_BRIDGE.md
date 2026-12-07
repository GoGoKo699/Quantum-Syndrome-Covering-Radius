# From Watrous to recovery after parity readout

A memory holds an unknown logical qubit across an odd block of physical
qubits. One noise interval rotates every physical qubit by the same calibrated
magnitude and hidden sign. Some stabilizer parities are then recorded in the
ordinary computational basis. The receiver has both the record and the
remaining block. The question is how well it can restore the original logical
qubit while preserving its correlations with a reference.

The educational anchor is **John Watrous, *The Theory of Quantum
Information***, Cambridge University Press, 2018. Section and theorem numbers
refer to the standard-layout author manuscript linked from the [author’s book
page](https://cs.uwaterloo.ca/~watrous/TQI/). The [manuscript
contents](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf) locate the
readings. The [milestone map](MILESTONES.md) organizes the learning route,
and the [science guide](../science/README.md) leads directly to the proofs.

## Read only the sections the proof uses

| Project use | Watrous manuscript | What to bring into the calculation |
|---|---|---|
| Basis changes, tensor factors and adjoints | [Sections 1.1.1–1.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | The logical qubit can be described in its $`X`$ basis, even though the checks are diagonal in the physical $`Z`$ basis. |
| Trace norms and the polar unitary | [Section 1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Singular values measure the magnitude of the off-diagonal operator. The polar decompositions follow Eqs. (1.157)–(1.158). |
| State reductions and a reference | [Sections 2.1.2–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | A reference detects loss of logical coherence. An environment can purify a classical mixture without becoming available to the decoder. |
| Allowed recovery operations | [Sections 2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | A channel is completely positive and trace preserving. Its isometric realization makes a contraction bound applicable even to recoveries using fresh ancillas. |
| Classical outcomes and projectors | [Sections 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | A projective check can record a bit while preserving superpositions in each eigenspace. The project specifies the operation on the retained qubits as well as the probability of each recorded outcome. |
| Equivalent environment proof | [Sections 3.2.1–3.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Watrous’s fidelity is the root fidelity. Theorem 3.22 connects it to the largest overlap attainable by acting on a purifying system. |
| Distance of the recovered channel from identity | [Sections 3.3.2–3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | The completely bounded trace norm, also called the diamond norm, allows an arbitrary reference. The project uses half this norm for a channel difference. |
| Random unitary noise | [Section 4.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) | A channel can be a classical mixture of unitary rotations, each of which still acts coherently within one realization. |

## Translate the notation into the experiment

| Object | Meaning here |
|---|---|
| $`V`$, an isometry | The fixed encoder sends $`\lvert 0\rangle`$ and $`\lvert 1\rangle`$ to the two constant computational strings. |
| $`U_h`$, a physical unitary | In a run with hidden sign $`h=\pm1`$, every qubit undergoes $`e^{-ih\theta X}`$. The receiver knows $`\theta`$ and the fair prior for $`h`$. |
| $`P_y`$, an orthogonal projector | It keeps precisely the computational strings with $`Hx=y`$. Measuring the prescribed checks implements $`\rho\mapsto\sum_y \lvert y\rangle\langle y\rvert\otimes P_y\rho P_y`$. |
| $`\lvert\Phi\rangle`$, a Bell state | One half enters the encoder and the other stays untouched. The overlap with the same Bell state after decoding defines entanglement fidelity $`F_e`$ for this benchmark. |
| $`F(P,Q)=\lVert\sqrt P\sqrt Q\rVert_1`$ | The root fidelity of two density operators in Watrous’s convention. It can describe two complementary states. The reconstructed Bell-state overlap has its own notation $`F_e`$. |
| $`\lVert A\rVert_1`$ and $`\tfrac12\lVert\Lambda-\mathrm{id}\rVert_\diamond`$ | The first sums the singular values of a matrix. The second is a channel error and optimizes trace distance over reference-assisted inputs. |

## From the apparatus to its remaining coherence

Each term of the physical rotation is indexed by a binary flip string $`x`$.
Its amplitude is proportional to
$`(-ih)^{|x|}\sin^{|x|}\theta\cos^{n-|x|}\theta`$, where $`|x|`$ counts
the flipped sites. The columns of $`H`$ tell which check bits would change
under one flip, so the outcome of a string is the binary sum of its selected
columns. An even row checks a stabilizer of the repetition code. It assigns
the same outcome to $`x`$ and its complement $`x+\mathbf1`$, allowing the
two components of the encoded qubit to persist in the same measurement
branch.

Since the block length is odd, one member of each complementary pair has
even weight and the other has odd weight. Their amplitudes have relative
phase $`\pm i`$. Their interference vanishes from the branch probability
while their amplitudes still matter to recovery. The resulting outcome law
is $`p_y=\Pr(HE=y)`$ for an auxiliary random string $`E`$ with independent
Bernoulli coordinates of probability $`\sin^2\theta`$. The auxiliary
classical distribution computes probabilities for this coherent model.

Change basis inside each measurement branch so that the two logical
$`X`$ eigenvalues label a qubit and a second register labels complementary
pairs. This second register holds information the recovery can act on.
The two possible values of $`h`$ give a rank-at-most-two operator $`M_y`$
on this register for the logical off-diagonal term. A recovery dilation
can use this term through a contraction, so its contribution to Bell
fidelity is bounded by $`\lVert M_y\rVert_1`$. Aligning the logical
branches by the polar unitary attains the bound, without using the sign.
The [recovery proof](../science/recovery.md) supplies both directions and
the equivalent complementary-state calculation.

The two terms in the rank-two calculation overlap with the same magnitude
in every branch. In the project's notation $`a=2^{-r}\sin^n(2\theta)`$
for $`0\le\theta\le\pi/4`$ and $`r=\mathrm{rank}H`$. Consequently
$`\lVert M_y\rVert_1=\sqrt{p_y^2-a^2}`$. Summing over all branches gives the
optimal error

```math
\epsilon_H(\theta)
 = \frac12\sum_{y:p_y>0}
     \bigl(p_y-\sqrt{p_y^2-a^2}\bigr).
```

The recovered logical channel can be chosen as a mixture of identity and
logical $`X`$, with $`X`$ applied with probability $`\epsilon_H`$. Its Bell
infidelity and half-diamond error both equal $`\epsilon_H`$. This
operational equality uses the attaining recovery and the arbitrary-recovery
Bell converse together.

## Work a complete five-site readout example

Use the outcome order listed by the two parity checks. For adjacent checks
$`Z_1Z_2,Z_2Z_3`$, a flip on site 1, 2, or 3 produces outcome $`10`$,
$`11`$, or $`01`$, respectively. For disjoint checks $`Z_1Z_2,Z_3Z_4`$,
a flip in the first pair produces $`10`$, and a flip in the second produces
$`01`$. Outcome $`11`$ requires two flips.

| Record | Minimum flips for adjacent checks | Minimum flips for disjoint checks |
|---|---:|---:|
| $`00`$ | 0 | 0 |
| $`01`$ | 1 | 1 |
| $`10`$ | 1 | 1 |
| $`11`$ | 1 | 2 |

For a fixed layout, if the minimum weight for record $`y`$ is $`d_y`$,
then $`p_y`$ has order $`\theta^{2d_y}`$. Rationalize the square root to
see that the error from the branch has order
$`a^2/p_y=\Theta(\theta^{2n-2d_y})`$. The largest $`d_y`$ therefore
controls the total small-angle error at fixed $`n,H`$. It is the covering
radius $`R(\ker H)`$, because the lightest string with a given syndrome is
the distance from that coset to the kernel code.

The adjacent and disjoint layouts both record two independent bits. Their
covering radii are 1 and 2, so their error orders are $`\theta^8`$ and
$`\theta^6`$. The [layout analysis](../science/check-layouts.md) extends
this computation to pair-check graphs and to higher-weight parities.

## Keep the sign fixed across rounds

For a repeated memory, keep the two signed instruments before averaging the sign. Their branch probabilities can agree while the residual logical phases differ. In the disjoint layout the canonical spectral measurement cancels the leading drift. Retaining one gauge bit and choosing the measurement from the tracked phase yields an $`O(u^4)`$ long-time Bell infidelity under Pauli feedback. Compare this with the adjacent layout’s $`O(u^6)`$ order in the [five-site comparison](../science/check-layouts.md#repeated-rounds-with-a-fixed-hidden-sign). Watrous’s sections on instruments and state discrimination also explain how a different, joint logical–gauge decoder can learn the fixed sign from the stored block. [Repeated-round proof and calculations](https://github.com/GoGoKo699/Quantum-Syndrome-Feedback/blob/main/science/partial-check-feedback.md)

## What this model lets you conclude

- The exponent belongs to a fixed odd repetition block, the common
  hidden-sign channel, and the prescribed measured parities. Changing the
  measurement while preserving its bit count can change the recovery
  problem.
- A check layout is compared by the stated rank, parity weights and
  available recovery. An ideal operation count also needs the connectivity
  and gate assumptions in the [recovery proof](../science/recovery.md).
- The small-angle result takes $`\theta\to0`$ at fixed code and layout.
  The [mixed-noise analysis](../science/mixed-noise.md) specifies how
  independent stochastic flips change the benchmark and which regimes
  preserve its conclusions.
- Watrous supplies the channel, norm and fidelity machinery. The
  branch calculation, covering-radius reduction, check comparison and
  mixed-noise model are developed in the project.

Continue with [the 30 milestones](MILESTONES.md), or check the formulas
directly with [the verification guide](../verification/README.md).
