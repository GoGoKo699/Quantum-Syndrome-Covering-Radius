# Science guide

How much protection remains after recording some of a repetition code’s stabilizer checks? The answer depends on the check layout even when its rank is fixed. The exact recovery error uses the probability of every recorded syndrome. At small rotation angle, the exponent is set by the covering radius of the binary code defined by the measured checks.

| Question | Scientific account |
|---|---|
| What noise and recovery operations does the result cover? | [Fixed encoding, drift and parity readout](model.md) |
| How can the receiver attain the exact error for every allowed check matrix? | [Optimal recovery and bounded-width implementation](recovery.md) |
| Which layouts preserve the strongest small-angle protection? | [Covering radius, pair geometry and Hamming blocks](check-layouts.md) |
| How do the five-site layouts compare under repeated feedback? | [Repeated rounds with a fixed hidden sign](check-layouts.md#repeated-rounds-with-a-fixed-hidden-sign) |
| How do independent bit flips change the guarantee? | [Mixed-noise bounds and the three-site crossover](mixed-noise.md) |
| Which ideas are inherited from earlier work? | [Related work](../references/RELATED_WORK.md) |
| Which finite comparisons can be reproduced? | [Verification](../verification/README.md) |

The [Watrous bridge](../learning/WATROUS_BRIDGE.md) introduces the proof tools and works through a complete five-site example. The [milestones](../learning/MILESTONES.md) give a route through the definitions, converse and layout consequences.
