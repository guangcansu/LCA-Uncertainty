from __future__ import annotations

import math
import random

PEDIGREE_TO_GSD = {
    1: 1.05,
    2: 1.10,
    3: 1.20,
    4: 1.35,
    5: 1.60,
}


def pedigree_to_gsd(score: int) -> float:
    if score < 1:
        score = 1
    if score > 5:
        score = 5
    return PEDIGREE_TO_GSD[score]


def sample_positive_lognormal(mean: float, pedigree_score: int, rng: random.Random) -> float:
    if mean == 0:
        return 0.0

    sign = -1.0 if mean < 0 else 1.0
    mean_abs = abs(mean)
    gsd = pedigree_to_gsd(pedigree_score)
    sigma = math.log(gsd)
    mu = math.log(mean_abs) - (sigma ** 2) / 2
    sample = rng.lognormvariate(mu, sigma)
    return sign * sample
