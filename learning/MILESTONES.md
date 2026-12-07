# Project understanding map

This map has **12 background/preliminaries milestones** and **18 narrative/innovation milestones**. The background brings the logical encoding, a shared hidden rotation sign, and measurement to the point where the recovery problem is well posed. The narrative uses the branch calculation to establish the optimum, then explains what it means for check layouts and circuit resources.

The [Watrous bridge](WATROUS_BRIDGE.md) gives the verified source and notation. The milestones are understanding targets shared by researchers and other readers. The [science guide](../science/README.md) leads to the exact proofs and assumptions.

## Route

| Phase | Milestones | Connection |
|---|---|---|
| Background/preliminaries | [M01](#m01-the-fixed-repetition-encoding)–[M04](#m04-a-sign-shared-by-the-block) | The encoded input, reference and common-sign noise |
| Background/preliminaries | [M05](#m05-even-z-parities-as-checks)–[M08](#m08-recovery-as-a-physical-channel) | Parity records, remaining data and allowed recovery |
| Background/preliminaries | [M09](#m09-logical-x-eigenspaces)–[M12](#m12-the-complete-single-round-question) | Logical coherence, rare records and the complete model |
| Narrative/innovation | [M13](#m13-from-rotations-to-flip-string-amplitudes)–[M17](#m17-evaluate-the-branch-trace-norm) | From the rotation amplitudes to the branch trace norm |
| Narrative/innovation | [M18](#m18-the-converse-for-arbitrary-recovery)–[M22](#m22-the-endpoints-of-the-readout-choice) | A matching converse and decoder, with limiting interfaces |
| Narrative/innovation | [M23](#m23-the-rare-outcome-mechanism)–[M27](#m27-higher-weight-checks-and-syndrome-coverage) | Covering radius and layout choices |
| Narrative/innovation | [M28](#m28-circuit-resources-for-attaining-recovery)–[M30](#m30-the-full-recovery-and-layout-story) | Resources, mixed noise and the full scientific claim |

## Phase I — Background/preliminaries

### M01 The fixed repetition encoding

**Central question.** What exactly is being stored?

**Understanding target.** Describe how the two logical basis states occupy two orthogonal physical strings, and how the encoder maps a superposition of them to one state of the full block.

**Prerequisites.** None within this map.

**Conceptual connection.** An encoded qubit uses several physical systems for one unknown input. A logical superposition becomes one coherent state shared across the sites.

**Canonical sources.** [Watrous bridge](WATROUS_BRIDGE.md) · [Model and allowed operations](../science/model.md)

### M02 A Bell pair as a test input

**Central question.** Why keep an untouched reference?

**Understanding target.** Explain how Bell-state overlap measures whether recovery preserves both logical populations and coherence. Identify the reference qubit, the encoded block, and the decoded output.

**Prerequisites.** [M01](#m01-the-fixed-repetition-encoding).

**Conceptual connection.** Correctly recovering two basis states can still destroy the phase of a superposition. The reference carries this phase information into an observable recovery benchmark.

**Canonical sources.** [Model and allowed operations](../science/model.md) · [Watrous, ch. 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf)

### M03 A coherent rotation on one site

**Central question.** What can a single overrotation change?

**Understanding target.** Expand a rotation about the physical X axis as an identity term and a flip term. Interpret the imaginary relative phase and the flip probability for a computational-basis input and readout.

**Prerequisites.** [M01](#m01-the-fixed-repetition-encoding).

**Conceptual connection.** Two complex amplitudes can interfere before measurement. This local calculation supplies the weight and phase of every term in the block expansion.

**Canonical sources.** [Model and allowed operations](../science/model.md) · [Watrous, ch. 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf)

### M04 A sign shared by the block

**Central question.** What is random within a run and across runs?

**Understanding target.** Describe the channel as an equal mixture of two tensor-product unitaries, with the same hidden sign on every site within a run.

**Prerequisites.** [M03](#m03-a-coherent-rotation-on-one-site).

**Conceptual connection.** The sign average removes some interference terms across runs. The products inside each realization still retain coherence between different flip strings.

**Canonical sources.** [Model and allowed operations](../science/model.md) · [Watrous, ch. 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf)

### M05 Even Z parities as checks

**Central question.** Which parities preserve both encoded labels?

**Understanding target.** Compute the eigenvalue of a product of Z operators on a computational string. Explain why a check with even support has eigenvalue +1 on both repetition codewords.

**Prerequisites.** [M01](#m01-the-fixed-repetition-encoding).

**Conceptual connection.** A valid ordinary check is compatible with a superposition of the two codewords. These parities can still separate groups of error strings after the noise.

**Canonical sources.** [Model and allowed operations](../science/model.md) · [Watrous, ch. 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf)

### M06 A binary matrix for the record

**Central question.** What does a column of the check matrix mean?

**Understanding target.** Interpret the check record as the binary vector Hx. Identify the outcome of a single flip by one column and the outcome of several flips by a binary sum.

**Prerequisites.** [M03](#m03-a-coherent-rotation-on-one-site), [M05](#m05-even-z-parities-as-checks).

**Conceptual connection.** The rows specify operations and the columns specify what the operations see. The kernel consists of all strings with the zero record.

**Canonical sources.** [Model and allowed operations](../science/model.md) · [Check-layout theorems](../science/check-layouts.md)

### M07 A measurement with surviving data

**Central question.** What exactly does measuring the checks hand to recovery?

**Understanding target.** Describe the outcome-conditioned block as the projection onto one coset, with its classical label copied to a record. Track which coherences survive inside the coset.

**Prerequisites.** [M05](#m05-even-z-parities-as-checks), [M06](#m06-a-binary-matrix-for-the-record).

**Conceptual connection.** The recorded bits identify a subspace of the physical block. An unresolved pair of strings inside it can still interfere.

**Canonical sources.** [Model and allowed operations](../science/model.md) · [Watrous, ch. 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf)

### M08 Recovery as a physical channel

**Central question.** Which recovery operations enter the optimum?

**Understanding target.** Identify the outcome-conditioned completely positive trace-preserving map from the surviving data to the logical qubit and why it may use private ancillas.

**Prerequisites.** [M02](#m02-a-bell-pair-as-a-test-input), [M07](#m07-a-measurement-with-surviving-data).

**Conceptual connection.** The experiment fixes the measurement before recovery. Optimization over subsequent physical channels leaves room for joint coherent operations.

**Canonical sources.** [Model and allowed operations](../science/model.md) · [Watrous, ch. 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf)

### M09 Logical X eigenspaces

**Central question.** Why express coherence in the logical X basis?

**Understanding target.** Describe the plus and minus encoded superpositions and verify that the global product of physical X operators acts with opposite signs on them.

**Prerequisites.** [M01](#m01-the-fixed-repetition-encoding), [M05](#m05-even-z-parities-as-checks).

**Conceptual connection.** The noise and measured checks commute with the global product. This symmetry keeps the two eigenvalue sectors available for decoding as a logical label and a separate register.

**Canonical sources.** [Model and allowed operations](../science/model.md) · [Exact recovery proof](../science/recovery.md)

### M10 The size of an off-diagonal block

**Central question.** How can a matrix bound coherence transfer?

**Understanding target.** Define the trace norm through its singular values and describe how the polar unitary can align the singular directions to reach the trace-norm overlap.

**Prerequisites.** [M08](#m08-recovery-as-a-physical-channel), [M09](#m09-logical-x-eigenspaces).

**Conceptual connection.** The off-diagonal term can be nonpositive or non-Hermitian in a general basis. Its trace norm provides an operational upper bound because a channel dilation induces a contraction.

**Canonical sources.** [Watrous bridge](WATROUS_BRIDGE.md) · [Exact recovery proof](../science/recovery.md) · [Watrous, ch. 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf)

### M11 Coset leaders and weak noise

**Central question.** What makes one parity outcome rare?

**Understanding target.** Find the minimum Hamming weight among strings with a prescribed record and predict the leading order of the corresponding independent Bernoulli probability as the flip rate tends to zero.

**Prerequisites.** [M03](#m03-a-coherent-rotation-on-one-site), [M06](#m06-a-binary-matrix-for-the-record).

**Conceptual connection.** The lightest compatible flip strings set the first nonzero term of a branch probability. A quantum inference is still needed to turn that probability into channel error.

**Canonical sources.** [Model and allowed operations](../science/model.md) · [Check-layout theorems](../science/check-layouts.md)

### M12 The complete single-round question

**Central question.** What is held fixed when layouts are compared?

**Understanding target.** Specify the odd repetition encoder, one common random sign, calibrated angle, prescribed parity readout, full outcome retention, residual data and deterministic recovery objective.

**Prerequisites.** [M02](#m02-a-bell-pair-as-a-test-input), [M04](#m04-a-sign-shared-by-the-block), [M07](#m07-a-measurement-with-surviving-data), [M08](#m08-recovery-as-a-physical-channel), [M09](#m09-logical-x-eigenspaces), [M10](#m10-the-size-of-an-off-diagonal-block), [M11](#m11-coset-leaders-and-weak-noise).

**Conceptual connection.** The operation order defines the available information. The quantum task is to output a live logical qubit at the end of every run.

**Canonical sources.** [Science guide](../science/README.md) · [Model and allowed operations](../science/model.md)

## Phase II — Narrative/innovation

### M13 From rotations to flip-string amplitudes

**Central question.** What is the amplitude associated with a block pattern?

**Understanding target.** Multiply one-site terms to obtain the dependence on Hamming weight, angle and hidden sign. Follow the action of that pattern on both encoded basis vectors.

**Prerequisites.** [M03](#m03-a-coherent-rotation-on-one-site), [M04](#m04-a-sign-shared-by-the-block), [M12](#m12-the-complete-single-round-question).

**Conceptual connection.** The same error string produces complementary physical outputs from the two encoded labels. That pairs terms in the logical X basis.

**Canonical sources.** [Exact recovery proof](../science/recovery.md)

### M14 The odd block fixes a relative phase

**Central question.** Why does complementing a string change the amplitude parity?

**Understanding target.** Use the odd block length to choose one even representative per complementary pair. Explain why its amplitude and the odd partner's amplitude have vanishing real interference.

**Prerequisites.** [M09](#m09-logical-x-eigenspaces), [M13](#m13-from-rotations-to-flip-string-amplitudes).

**Conceptual connection.** Representatives and their complements remain together under even checks. The relative phase makes a branch probability independent of the hidden sign and the logical input.

**Canonical sources.** [Model and allowed operations](../science/model.md) · [Exact recovery proof](../science/recovery.md)

### M15 The branch probability and residual dimension

**Central question.** How much can a measured outcome tell the receiver?

**Understanding target.** Compute p_y by summing independent Bernoulli weights over the coset. Relate the rank of H to the number of residual complementary pairs.

**Prerequisites.** [M06](#m06-a-binary-matrix-for-the-record), [M07](#m07-a-measurement-with-surviving-data), [M14](#m14-the-odd-block-fixes-a-relative-phase).

**Conceptual connection.** The Bernoulli description is exact for the record. The conditional quantum block still contains interference among different complementary pairs.

**Canonical sources.** [Model and allowed operations](../science/model.md) · [Exact recovery proof](../science/recovery.md)

### M16 Construct the logical coherence block

**Central question.** Where do the hidden-sign amplitudes enter recovery?

**Understanding target.** Use the even and odd amplitudes on the complementary pairs to express the logical off-diagonal term in each recorded branch. Explain the rank bound after averaging over the fair sign.

**Prerequisites.** [M10](#m10-the-size-of-an-off-diagonal-block), [M13](#m13-from-rotations-to-flip-string-amplitudes), [M14](#m14-the-odd-block-fixes-a-relative-phase), [M15](#m15-the-branch-probability-and-residual-dimension).

**Conceptual connection.** The hidden sign exchanges the contributions of the odd amplitudes. The proof uses their difference of rank-one matrices in a basis with even representatives.

**Canonical sources.** [Exact recovery proof](../science/recovery.md)

### M17 Evaluate the branch trace norm

**Central question.** Why do the phases yield a single square root?

**Understanding target.** Express the trace norm of the difference of two rank-one operators through the vector norms and their overlap. Identify the coset-independent overlap contribution from the complement product.

**Prerequisites.** [M15](#m15-the-branch-probability-and-residual-dimension), [M16](#m16-construct-the-logical-coherence-block).

**Conceptual connection.** The sum of squared norms is p_y, while the overlap magnitude depends on the common angle and the size of the coset. This gives the branch coherence in terms of two scalars.

**Canonical sources.** [Exact recovery proof](../science/recovery.md)

### M18 The converse for arbitrary recovery

**Central question.** Why is a better decoder impossible under these measurements?

**Understanding target.** Bound the contribution of any recovery to the Bell overlap using the trace-norm bound on its off-diagonal term and the upper limits on its two diagonal terms.

**Prerequisites.** [M02](#m02-a-bell-pair-as-a-test-input), [M08](#m08-recovery-as-a-physical-channel), [M10](#m10-the-size-of-an-off-diagonal-block), [M17](#m17-evaluate-the-branch-trace-norm).

**Conceptual connection.** The bound holds for an arbitrary physical recovery in each branch. It accommodates recoveries that preserve or mix the logical X eigenstates.

**Canonical sources.** [Exact recovery proof](../science/recovery.md) · [Watrous, ch. 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf)

### M19 An attaining measurement and correction

**Central question.** How can the allowed receiver reach the bound?

**Understanding target.** Describe how a sign measurement of the Hermitian residual operator selects a conditional logical X correction after decoding. Explain why the sign here is a measurement outcome, with the drift still hidden from the receiver.

**Prerequisites.** [M09](#m09-logical-x-eigenspaces), [M16](#m16-construct-the-logical-coherence-block), [M18](#m18-the-converse-for-arbitrary-recovery).

**Conceptual connection.** The conditional phase alignment achieves the trace norm while preserving the two logical X populations. This supplies a constructive recovery on every recorded branch.

**Canonical sources.** [Exact recovery proof](../science/recovery.md)

### M20 One logical error parameter

**Central question.** When do Bell infidelity and half-diamond error agree?

**Understanding target.** Show that preserving logical X populations and shrinking their coherence produces a mixture of logical identity and logical X. Identify the mixture coefficient as the error in both metrics.

**Prerequisites.** [M02](#m02-a-bell-pair-as-a-test-input), [M18](#m18-the-converse-for-arbitrary-recovery), [M19](#m19-an-attaining-measurement-and-correction).

**Conceptual connection.** The optimal Bell bound also lower-bounds the half-diamond error using a reference-assisted input. The attained mixture reaches that lower bound.

**Canonical sources.** [Exact recovery proof](../science/recovery.md) · [Watrous, ch. 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf)

### M21 Average all the recorded branches

**Central question.** How does a conditional calculation become the experiment's exact error?

**Understanding target.** Assemble the branch trace norms into the exact optimal error formula and handle zero-probability branches by continuity or omission. Interpret the prefactor from Bell-state overlap.

**Prerequisites.** [M15](#m15-the-branch-probability-and-residual-dimension), [M17](#m17-evaluate-the-branch-trace-norm), [M20](#m20-one-logical-error-parameter).

**Conceptual connection.** The branch weights are already in the trace norms, so the total uses every run. At zero angle the experiment recovers the input exactly.

**Canonical sources.** [Exact recovery proof](../science/recovery.md)

### M22 The endpoints of the readout choice

**Central question.** What changes between no recorded checks and a full ordinary syndrome?

**Understanding target.** Use the exact formula for the single coset when no checks are measured. For the full syndrome, explain why each pair contributes its smaller probability and why the sum is the majority tail through angle π/4.

**Prerequisites.** [M15](#m15-the-branch-probability-and-residual-dimension), [M21](#m21-average-all-the-recorded-branches).

**Conceptual connection.** The endpoints compare two measured interfaces for the same encoder and physical noise. A full record resolves each complementary pair without identifying which member occurred.

**Canonical sources.** [Exact recovery proof](../science/recovery.md) · [Check-layout theorems](../science/check-layouts.md)

### M23 The rare-outcome mechanism

**Central question.** Why can a rare parity record dominate the total loss?

**Understanding target.** Rationalize the branch error and compare its order to the ratio of the squared complement-overlap term and the branch probability.

**Prerequisites.** [M11](#m11-coset-leaders-and-weak-noise), [M17](#m17-evaluate-the-branch-trace-norm), [M21](#m21-average-all-the-recorded-branches).

**Conceptual connection.** For fixed n and H the complement product supplies the same numerator in each branch. A branch requiring more flips has a smaller denominator and a lower error exponent.

**Canonical sources.** [Exact recovery proof](../science/recovery.md) · [Check-layout theorems](../science/check-layouts.md)

### M24 The covering radius theorem

**Central question.** Which coding parameter determines the exponent?

**Understanding target.** Relate the largest minimum flip weight over all records to the covering radius of the kernel code. Obtain the fixed-layout small-angle exponent from that maximum.

**Prerequisites.** [M06](#m06-a-binary-matrix-for-the-record), [M11](#m11-coset-leaders-and-weak-noise), [M23](#m23-the-rare-outcome-mechanism).

**Conceptual connection.** The rank counts independent outcome bits. The covering radius instead controls the rarest leading-weight outcome, so it carries information about the chosen checks.

**Canonical sources.** [Check-layout theorems](../science/check-layouts.md)

### M25 Pair checks and connected components

**Central question.** How can graph structure determine a coset's smallest weight?

**Understanding target.** Represent each pair parity as an edge. Within a connected component, use its edge labels to reconstruct a bit string up to complement and select the lighter representative.

**Prerequisites.** [M05](#m05-even-z-parities-as-checks), [M06](#m06-a-binary-matrix-for-the-record), [M24](#m24-the-covering-radius-theorem).

**Conceptual connection.** The largest minimum weight in a component is the floor of half its size. Summing over components links the exponent to the number of odd-sized components.

**Canonical sources.** [Check-layout theorems](../science/check-layouts.md)

### M26 Same readout rank, different exponent

**Central question.** How do two five-site layouts differ despite producing the same number of bits?

**Understanding target.** Compute the lightest flip patterns for all four records of two adjacent checks and two disjoint checks. Use their maximum weights to predict the orders of the two optimal errors.

**Prerequisites.** [M24](#m24-the-covering-radius-theorem), [M25](#m25-pair-checks-and-connected-components).

**Conceptual connection.** A shared site produces a two-bit syndrome from a single flip. In the disjoint layout that syndrome requires two flips, lowering the exponent from 8 to 6. For repeated storage under a fixed hidden sign, compare the canonical phase drift and the effect of retaining one extra gauge bit in the same two layouts.

**Canonical sources.** [Watrous bridge](WATROUS_BRIDGE.md) · [Check-layout theorems](../science/check-layouts.md) · [Verifier guide and reproductions](../verification/README.md) · [Repeated-round comparison](../science/check-layouts.md#repeated-rounds-with-a-fixed-hidden-sign)

### M27 Higher-weight checks and syndrome coverage

**Central question.** When can every nonzero outcome be reached with one flip?

**Understanding target.** Identify the requirement that every nonzero syndrome appear as a column, and see how the Hamming parity-check construction supplies it with even rows at rank r ≥ 2 and block length n ≥ 2ʳ − 1.

**Prerequisites.** [M05](#m05-even-z-parities-as-checks), [M06](#m06-a-binary-matrix-for-the-record), [M24](#m24-the-covering-radius-theorem), [M26](#m26-same-readout-rank-different-exponent).

**Conceptual connection.** Radius one is the smallest possible at positive rank. Higher-weight checks can attain it for more outcome bits, with different physical parity supports and measurement costs.

**Canonical sources.** [Check-layout theorems](../science/check-layouts.md)

### M28 Circuit resources for attaining recovery

**Central question.** When does an optimal channel yield a compact circuit?

**Understanding target.** Identify the check computation, branch-conditioned decoding, residual measurement and logical correction as distinct circuit steps. Track the assumptions that permit a bounded-width compression.

**Prerequisites.** [M19](#m19-an-attaining-measurement-and-correction), [M25](#m25-pair-checks-and-connected-components), [M27](#m27-higher-weight-checks-and-syndrome-coverage).

**Conceptual connection.** The small span of post-noise states allows compact ideal processing for suitable layouts. Circuit synthesis for a general matrix H is a separate resource question.

**Canonical sources.** [Exact recovery proof](../science/recovery.md) · [Check-layout theorems](../science/check-layouts.md)

### M29 Stochastic errors and falsifiable checks

**Central question.** Which features of the conclusion can be tested beyond the pure sign model?

**Understanding target.** Compare the pure hidden-sign branch calculation with the independently flipped extension and explain how a direct coherence-block computation can test a proposed formula at finite n.

**Prerequisites.** [M16](#m16-construct-the-logical-coherence-block), [M18](#m18-the-converse-for-arbitrary-recovery), [M22](#m22-the-endpoints-of-the-readout-choice), [M24](#m24-the-covering-radius-theorem), [M28](#m28-circuit-resources-for-attaining-recovery).

**Conceptual connection.** Independent bit flips change the channel, while numerical reproduction checks concrete cases of the stated models. The analytic exponent refers to its own limiting regime.

**Canonical sources.** [Mixed-noise analysis](../science/mixed-noise.md) · [Verifier guide and reproductions](../verification/README.md)

### M30 The full recovery and layout story

**Central question.** Why does the choice of parity readout affect the best achievable quantum recovery?

**Understanding target.** Explain the chain from allowed readout to complementary pairs, surviving quantum coherence, the exact optimal error, and the role of the covering radius. State the fixed-block scope and the circuit assumptions separately from the exponent.

**Prerequisites.** [M12](#m12-the-complete-single-round-question), [M20](#m20-one-logical-error-parameter), [M21](#m21-average-all-the-recorded-branches), [M22](#m22-the-endpoints-of-the-readout-choice), [M24](#m24-the-covering-radius-theorem), [M26](#m26-same-readout-rank-different-exponent), [M27](#m27-higher-weight-checks-and-syndrome-coverage), [M28](#m28-circuit-resources-for-attaining-recovery), [M29](#m29-stochastic-errors-and-falsifiable-checks).

**Conceptual connection.** An operational measurement choice becomes a classical code-design parameter through a quantum recovery calculation. A useful choice specifies the parity supports as well as the amount of data recorded.

**Canonical sources.** [Science guide](../science/README.md) · [Model and allowed operations](../science/model.md) · [Exact recovery proof](../science/recovery.md) · [Check-layout theorems](../science/check-layouts.md) · [Mixed-noise analysis](../science/mixed-noise.md) · [Verifier guide and reproductions](../verification/README.md)

