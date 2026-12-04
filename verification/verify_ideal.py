"""Compare the syndrome-coset theorem against direct quantum trace norms."""
from itertools import combinations
from math import comb, cos, sin, sqrt

import numpy as np


def partition_by_syndrome(n, checks):
    sectors = {}
    for error in range(1 << n):
        label = tuple((error & check).bit_count() % 2 for check in checks)
        sectors.setdefault(label, []).append(error)
    assert len(sectors) == 1 << len(checks), "Checks must be independent"
    return sectors.values()


def check_model(n, checks, angle):
    sectors = partition_by_syndrome(n, checks)
    all_bits = (1 << n) - 1
    amplitudes = np.array(
        [cos(angle) ** (n - w) * (-1j * sin(angle)) ** w for w in range(n + 1)]
    )
    offdiag_cardinality = 2 ** (-len(checks)) * sin(2 * angle) ** n
    radius = 0
    predicted = 0.0
    direct_root_fidelity = 0.0
    for sector in sectors:
        weights = [error.bit_count() for error in sector]
        radius = max(radius, min(weights))
        probability = sum(abs(amplitudes[w]) ** 2 for w in weights)
        square_root = sqrt(max(0, probability**2 - offdiag_cardinality**2))
        predicted += offdiag_cardinality**2 / (2 * (probability + square_root))

        representatives = [error for error in sector if error < (error ^ all_bits)]
        direct = np.array([amplitudes[error.bit_count()] for error in representatives])
        complement = np.array(
            [amplitudes[(error ^ all_bits).bit_count()] for error in representatives]
        )
        positive = direct + complement
        negative = direct - complement
        cross = np.outer(positive, negative.conj()).real
        direct_root_fidelity += np.linalg.svd(cross, compute_uv=False).sum()

    np.testing.assert_allclose(predicted, (1 - direct_root_fidelity) / 2, atol=5e-15)
    if len(checks) == n - 1:
        prob = sin(angle) ** 2
        majority = sum(comb(n, w) * prob**w * (1 - prob)**(n - w)
                       for w in range(n // 2 + 1, n + 1))
        np.testing.assert_allclose(predicted, majority, atol=5e-15)
    return predicted, 2 * (n - radius)


def main():
    validation_cases = 0
    for n in (3, 5, 7):
        standard = tuple((1 << j) | (1 << (j + 1)) for j in range(n - 1))
        families = [tuple(c) for size in range(n) for c in combinations(standard, size)]
        families += [(0b1111,)] if n >= 5 else []
        if n >= 5:
            families += [(0b1111, 0b11000), (0b10111, 0b11011)]
        for checks in families:
            for angle in (0.11, 0.21, 0.4, 0.7):
                check_model(n, checks, angle)
                validation_cases += 1

    for label, checks in {"none": (), "adjacent": (3, 6), "disjoint": (3, 12),
                          "all": (3, 6, 12, 24)}.items():
        infidelity, exponent = check_model(5, checks, 0.15)
        print(f"{label:>8}  infidelity={infidelity:.9g}  predicted power={exponent}")
    print(f"{validation_cases} exact-formula versus direct trace-norm cases")

    hamming_checks = tuple(
        sum(1 << index for index in range(7) if (index + 1) & (1 << row))
        for row in range(3)
    )
    assert check_model(7, hamming_checks, 0.15)[1] == 12
    print("Seven-site rank-three Hamming checks have covering radius one.")
