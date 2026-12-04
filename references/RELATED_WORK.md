# Related work

## Coherent errors on a repetition code

[Greenbaum and Dutton](https://arxiv.org/abs/1612.03908) derive coherent and incoherent contributions to the logical repetition-code channel. [Huang, Doherty, and Flammia](https://arxiv.org/abs/1805.08227) derive the conditional repetition-code channel after full syndrome extraction, including the odd-length parity property used here. [Iverson and Preskill](https://arxiv.org/abs/1912.04319) analyze logical coherence for coherent physical errors under minimum-weight correction. The present decoder receives a prescribed partial parity record and the residual quantum state. This interface permits the exact dependence on the row space of the measured check matrix and a circuit that uses residual gauge coherence. At full syndrome and fair common sign, the result recovers the exact binomial majority tail.

[Morales-Hashemi, Smith, and Cao](https://arxiv.org/abs/2610.03545) use a spatially common sign to study which temporal noise correlations a decoder must calibrate across multiple rounds. The present calculation takes a fixed sign distribution in a single round and varies which ordinary parity observables are measured. The corresponding optimization concerns the information lost by this measurement before recovery.

## Recovery and check design

[Bény and Oreshkov](https://arxiv.org/abs/0907.5391) connect recovery to environmental distinguishability in general approximate quantum error correction. [Watrous](https://cs.uwaterloo.ca/~watrous/TQI/) supplies the trace-norm variational principle, fidelity, discrimination and channel metrics used in the direct recovery proof. The binary discrimination result here identifies a specific pair of pinched physical codeword states whose trace norm is attained by a recovery on an unknown logical qubit.

[Puri et al.](https://doi.org/10.1126/sciadv.aay5901) use stabilizer products to design classical measurement codes for stochastic data and measurement faults. [Berthusen et al.](https://doi.org/10.1103/ps3r-wf84) study adaptive extraction of a subset of checks to reduce the cost of QEC cycles. The covering radius arises here from the rarest syndrome class in exact coherent recovery after an ideal prescribed readout, with further quantum processing of the gauge. The rank-matched examples hold the number of recorded independent outcomes fixed. The weight-four layout changes the physical support of the checks.

See the [bibliography](references.bib) for structured citations.
