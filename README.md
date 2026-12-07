# Quantum Syndrome Covering Radius

**Which stabilizer checks should a decoder read out when every physical qubit undergoes the same signed rotation?** For a fixed odd repetition block and an unknown common sign, the classical covering radius of the measured checks determines the best possible small-angle error. Two equally large syndrome records can lead to different logical error orders.

The noise is a single common rotation $`e^{-ih\theta X}`$ per site, with known magnitude and a fair hidden sign h. An ideal readout records a prescribed set of even $`Z`$-parity checks with binary matrix H. The decoder receives the record and all remaining data. For each syndrome y, let $`p_y`$ be its probability under independent Bernoulli errors with parameter $`\sin^2\theta`$, and let r be the rank of H. The optimal deterministic recovery has the same error in Bell-state entanglement infidelity and half-diamond distance:

```math
\varepsilon_H(\theta)=
\frac12\sum_y\left[p_y-\sqrt{p_y^2-4^{-r}\sin^{2n}(2\theta)}\right],
\qquad
\varepsilon_H(\theta)=\Theta\!\left(\theta^{2n-2R(\ker H)}\right).
```

Here $`R(\ker H)`$ is the largest minimum error weight among the check outcomes. The asymptotic statement takes $`\theta`$ to zero at fixed H and n.

| Ordinary readout in a five-site block | Recorded bits | Small-angle error |
| --- | ---: | --- |
| None | 0 | $`\Theta(\theta^{10})`$ |
| Two adjacent pair checks | 2 | $`\Theta(\theta^8)`$ |
| Two disjoint pair checks | 2 | $`\Theta(\theta^6)`$ |
| Full syndrome | 4 | $`\Theta(\theta^6)`$ |

Pair-check graphs reduce the covering radius to their connected-component sizes. Weight-four Hamming checks achieve a larger exponent than any pair-check graph of the same rank in the stated block construction. These comparisons keep the prescribed measurement interface explicit.

For repeated storage under one fixed hidden sign, the disjoint layout’s canonical decoder cancels the leading logical drift even when the gauge bit is available. A different gauge measurement restores feedback control. The [five-site repeated-round comparison](science/check-layouts.md#repeated-rounds-with-a-fixed-hidden-sign) gives the error orders with each record and links to the [proof and finite checks](https://github.com/GoGoKo699/Quantum-Syndrome-Feedback/blob/main/science/partial-check-feedback.md).

## Run the recovery

1. **Encode and read the prescribed checks.** Encode one qubit in n odd carriers. After the common rotation, record the chosen even-parity syndromes and keep the remaining physical state.
2. **Decode and measure the gauge.** Use a Clifford decoding to split the logical qubit from its gauge. Conditioned on the record, measure the positive versus negative spectral subspaces of the gauge coherence operator.
3. **Correct and return the logical qubit.** Apply logical X for a negative outcome. Keep every trial. For pair-check graphs, the explicit bounded-width construction uses $`O(n)`$ ideal gates with all-to-all connectivity and calibrated controls. The general trace-norm formula permits arbitrary H.

## Independent bit flips

With independent unobserved flips of probability q, the exact recovery error equals a binary state-discrimination error after the prescribed check readout. For three sites with no ordinary readout, the combined error has order $`\theta^6+q\theta^2+q^2`$. The $`\theta^6`$ law persists through $`q=O(\theta^4)`$, and the mixed term dominates for $`\theta^4\ll q\ll\theta^2`$. This is a single-round result at fixed block length with calibrated noise and ideal operations.

## Read and reproduce

| Question | Route |
| --- | --- |
| What does the receiver get? | [Model and metrics](science/model.md) |
| Why is the recovery optimal? | [Trace-norm proof and circuit](science/recovery.md) |
| Which check layouts preserve the best power? | [Covering radius and layout examples](science/check-layouts.md) |
| How do independent flips change the result? | [Mixed noise](science/mixed-noise.md) |
| Which ingredients come from earlier work? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

The [science guide](science/README.md) and [LLM reading guide](llms.txt) map the proof routes. The [Watrous bridge](learning/WATROUS_BRIDGE.md) pairs selected sections of *The Theory of Quantum Information* with a worked check-record comparison. The [30 milestones](learning/MILESTONES.md) form a self-directed learning route.

From the repository root run `python3 verification/run_all.py` with NumPy installed. The [verification guide](verification/README.md) lists the independent calculations and their scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
