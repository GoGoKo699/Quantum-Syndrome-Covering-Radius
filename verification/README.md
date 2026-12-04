# Verification

Run from the repository root with Python 3.10 or newer and NumPy installed.

```bash
python3 verification/run_all.py
```

The ideal check enumerates syndrome sectors and builds their logical coherence operators directly from the two signed rotation amplitudes. It compares the resulting trace norms against the closed form in 360 parameter and parity-check cases at lengths three, five, and seven. The full-rank cases are also compared with the binomial majority tail. The printed five-site example gives the predicted powers for no checks, two adjacent checks, two disjoint checks, and the full syndrome.

The mixed-noise check independently forms three-site physical codeword output matrices as tensor products. It diagonalizes their pinched difference for 468 combinations of angle, independent flip probability, and ordinary check rank. It compares the result with all three closed forms in [the mixed-noise theorem](../science/mixed-noise.md).

The small examples also enumerate covering radii for full, adjacent, disjoint, and seven-site Hamming check layouts. Finite matrix calculations validate these instances. The [operator proof](../science/recovery.md), [covering-radius calculation](../science/check-layouts.md), and [mixed-noise derivation](../science/mixed-noise.md) establish the general statements in their specified domains.
