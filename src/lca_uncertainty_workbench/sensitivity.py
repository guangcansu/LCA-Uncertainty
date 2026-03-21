from __future__ import annotations

from math import sqrt


def _ranks(values: list[float]) -> list[float]:
    pairs = sorted(enumerate(values), key=lambda item: item[1])
    ranks = [0.0] * len(values)
    for rank, (index, _) in enumerate(pairs, start=1):
        ranks[index] = float(rank)
    return ranks


def _pearson(left: list[float], right: list[float]) -> float:
    if len(left) != len(right) or not left:
        return 0.0
    left_mean = sum(left) / len(left)
    right_mean = sum(right) / len(right)
    numerator = sum((a - left_mean) * (b - right_mean) for a, b in zip(left, right))
    left_den = sqrt(sum((a - left_mean) ** 2 for a in left))
    right_den = sqrt(sum((b - right_mean) ** 2 for b in right))
    if left_den == 0 or right_den == 0:
        return 0.0
    return numerator / (left_den * right_den)


def rank_correlation(left: list[float], right: list[float]) -> float:
    return _pearson(_ranks(left), _ranks(right))
