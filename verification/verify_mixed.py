"""Check the three-qubit mixed-noise solution using physical state matrices."""

from itertools import product

import numpy as np


def measured_discrimination_coherence(angle, flip_probability, checks):
    sine = np.sin(angle)
    cosine = np.cos(angle)
    attenuation = 1 - 2 * flip_probability
    excited_population = flip_probability + attenuation * sine**2
    coherence = 1j * attenuation * sine * cosine
    state = np.array(
        [[1 - excited_population, coherence],
         [coherence.conjugate(), excited_population]]
    )
    plus_output = np.kron(np.kron(state, state), state)
    zero_input = (plus_output + plus_output.conjugate()) / 2
    one_input = zero_input[::-1, ::-1]
    observed_syndromes = [
        tuple((basis_word & check).bit_count() % 2 for check in checks)
        for basis_word in range(8)
    ]
    keep_entry = np.array(
        [[left == right for right in observed_syndromes] for left in observed_syndromes]
    )
    difference = keep_entry * (zero_input - one_input)
    return np.abs(np.linalg.eigvalsh(difference)).sum() / 2


def predicted_coherence(angle, flip_probability, check_rank):
    t = (np.sin(angle) * np.cos(angle)) ** 2
    v = 1 - 2 * flip_probability
    b = flip_probability * (1 - flip_probability)
    d = np.cos(2 * angle)
    if check_rank == 0:
        return d * v * (2 * b + np.sqrt(1 + 4 * t * v**2 + 16 * t**2 * v**4))
    if check_rank == 1:
        return d * v * (2 * b + 2 * t * v**2 + np.sqrt(1 + 4 * t**2 * v**4))
    return d * v * (2 * b + 2 * t * v**2 + 1)


def main():
    check_sets = [(), (0b011,), (0b011, 0b110)]
    cases = product(np.linspace(0, np.pi / 4, 12), np.linspace(0, 0.5, 13), check_sets)
    comparisons = 0
    for angle, flip_probability, checks in cases:
        actual = measured_discrimination_coherence(angle, flip_probability, checks)
        predicted = predicted_coherence(angle, flip_probability, len(checks))
        np.testing.assert_allclose(actual, predicted, atol=2e-15, rtol=1e-13)
        comparisons += 1
    print(f"Mixed-noise formula matched physical-state discrimination in {comparisons} cases.")


if __name__ == "__main__":
    main()
