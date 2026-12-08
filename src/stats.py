"""
Statistics for paired comparisons, standard library only (no scipy needed).

  wilcoxon(x, y)        Wilcoxon signed-rank test, two-sided. Matches
                        scipy.stats.wilcoxon defaults: zeros dropped ("wilcox"),
                        same exact/approximate switching rule as scipy
                        (exact for small samples, otherwise the normal
                        approximation with tie correction).
  rank_biserial(x, y)   matched-pairs rank-biserial correlation (effect size, -1..1)
  a12(x, y)             Vargha-Delaney A12: P(X > Y) + 0.5 P(X = Y)
  bootstrap_ci(d)       percentile bootstrap CI of the mean
  holm(pvalues)         Holm-Bonferroni adjusted p-values

Unit of analysis: one value per target program (repeats averaged first), so
repeated runs of the same program are not counted as independent samples.
"""
from __future__ import annotations

import math
import random
from statistics import mean, median, stdev


def _ranks(values: list[float]) -> tuple[list[float], list[int]]:
    """Average ranks (1-based) and the sizes of tie groups."""
    order = sorted(range(len(values)), key=lambda i: values[i])
    ranks = [0.0] * len(values)
    ties, i = [], 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        avg = (i + j) / 2 + 1
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        if j > i:
            ties.append(j - i + 1)
        i = j + 1
    return ranks, ties


def _phi(z: float) -> float:
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def wilcoxon(x: list[float], y: list[float]) -> dict:
    n_all = len(x)
    d = [a - b for a, b in zip(x, y) if a - b != 0]
    n = len(d)
    if n == 0:
        return {"n": 0, "statistic": 0.0, "p": 1.0, "method": "all differences zero"}
    ranks, ties = _ranks([abs(v) for v in d])
    w_plus = sum(r for r, v in zip(ranks, d) if v > 0)
    w_minus = n * (n + 1) / 2 - w_plus
    stat = min(w_plus, w_minus)
    # Same rule as scipy.stats.wilcoxon(method="auto"): exact when there are no
    # ties or zeros and n <= 50, or when the sample is tiny (n <= 13).
    if (n_all <= 50 and not ties and n == n_all) or n_all <= 13:
        # Exact null distribution of W+ over all 2^n sign flips, by dynamic
        # programming on doubled ranks (integers even when ranks are tied).
        r2 = [int(round(2 * r)) for r in ranks]
        counts = [0] * (sum(r2) + 1)
        counts[0] = 1
        for r in r2:
            for s in range(len(counts) - 1, r - 1, -1):
                counts[s] += counts[s - r]
        cutoff = int(round(2 * stat))
        p = min(1.0, 2 * sum(counts[: cutoff + 1]) / 2 ** n)
        return {"n": n, "statistic": stat, "p": p, "method": "exact",
                "z": None, "w_plus": w_plus}
    mu = n * (n + 1) / 4
    var = n * (n + 1) * (2 * n + 1) / 24 - sum(t ** 3 - t for t in ties) / 48
    z = (stat - mu) / math.sqrt(var) if var > 0 else 0.0
    return {"n": n, "statistic": stat, "p": min(1.0, 2 * _phi(-abs(z))),
            "method": "normal approximation", "z": z, "w_plus": w_plus}


def rank_biserial(x: list[float], y: list[float]) -> float:
    d = [a - b for a, b in zip(x, y) if a - b != 0]
    if not d:
        return 0.0
    ranks, _ = _ranks([abs(v) for v in d])
    total = len(d) * (len(d) + 1) / 2
    w_plus = sum(r for r, v in zip(ranks, d) if v > 0)
    return (w_plus - (total - w_plus)) / total


def a12(x: list[float], y: list[float]) -> float:
    gt = sum(1 for a in x for b in y if a > b)
    eq = sum(1 for a in x for b in y if a == b)
    return (gt + 0.5 * eq) / (len(x) * len(y))


def a12_magnitude(a: float) -> str:
    d = abs(a - 0.5)
    return "negligible" if d < 0.06 else "small" if d < 0.14 else "medium" if d < 0.21 else "large"


def bootstrap_ci(values: list[float], level: float = 0.95, resamples: int = 10000,
                 seed: int = 565) -> tuple[float, float]:
    if not values:
        return (float("nan"), float("nan"))
    rng = random.Random(seed)
    n = len(values)
    means = sorted(sum(rng.choice(values) for _ in range(n)) / n for _ in range(resamples))
    lo = means[int((1 - level) / 2 * resamples)]
    hi = means[int((1 + level) / 2 * resamples) - 1]
    return lo, hi


def holm(pvalues: list[float]) -> list[float]:
    m = len(pvalues)
    order = sorted(range(m), key=lambda i: pvalues[i])
    adjusted, running = [0.0] * m, 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * pvalues[i]))
        adjusted[i] = running
    return adjusted


def describe(values: list[float]) -> dict:
    return {"n": len(values), "mean": mean(values) if values else float("nan"),
            "median": median(values) if values else float("nan"),
            "sd": stdev(values) if len(values) > 1 else 0.0,
            "min": min(values) if values else float("nan"),
            "max": max(values) if values else float("nan")}


def compare(label: str, a: list[float], b: list[float], name_a: str, name_b: str) -> dict:
    """Full paired comparison of a vs b (same targets, same order)."""
    diffs = [x - y for x, y in zip(a, b)]
    w = wilcoxon(a, b)
    lo, hi = bootstrap_ci(diffs)
    return {
        "comparison": label, "a": name_a, "b": name_b, "n_targets": len(a),
        "mean_a": mean(a), "mean_b": mean(b), "mean_diff": mean(diffs),
        "median_diff": median(diffs), "ci95_low": lo, "ci95_high": hi,
        "a_better": sum(d > 0 for d in diffs), "ties": sum(d == 0 for d in diffs),
        "b_better": sum(d < 0 for d in diffs),
        "wilcoxon_stat": w["statistic"], "wilcoxon_n": w["n"], "p": w["p"],
        "test_method": w["method"], "rank_biserial": rank_biserial(a, b),
        "a12": a12(a, b), "a12_magnitude": a12_magnitude(a12(a, b)),
    }


def spearman(x: list[float], y: list[float]) -> float:
    """Spearman rank correlation (average ranks for ties)."""
    rx, _ = _ranks(list(x))
    ry, _ = _ranks(list(y))
    mx, my = mean(rx), mean(ry)
    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    vx = math.sqrt(sum((a - mx) ** 2 for a in rx))
    vy = math.sqrt(sum((b - my) ** 2 for b in ry))
    return cov / (vx * vy) if vx and vy else float("nan")


def spearman_ci(x: list[float], y: list[float], resamples: int = 2000, seed: int = 565):
    rng = random.Random(seed)
    idx = list(range(len(x)))
    vals = []
    for _ in range(resamples):
        s = [rng.choice(idx) for _ in idx]
        r = spearman([x[i] for i in s], [y[i] for i in s])
        if not math.isnan(r):
            vals.append(r)
    vals.sort()
    if not vals:
        return float("nan"), float("nan")
    return vals[int(0.025 * len(vals))], vals[int(0.975 * len(vals)) - 1]


def _chi2_sf(x: float, df: int) -> float:
    """Upper tail of the chi-square distribution (exact closed forms)."""
    if x <= 0:
        return 1.0
    if df % 2 == 0:
        term, total = 1.0, 1.0
        for i in range(1, df // 2):
            term *= (x / 2) / i
            total += term
        return math.exp(-x / 2) * total
    # odd df: start from df = 1 and add terms
    total = math.erfc(math.sqrt(x / 2))
    term = math.sqrt(2 * x / math.pi) * math.exp(-x / 2)
    for k in range(1, (df - 1) // 2 + 1):
        total += term
        term *= x / (2 * k + 1)
    return min(1.0, total)


def friedman(*groups: list[float]) -> dict:
    """Friedman test for k related samples (one block per target), with tie
    correction (matches scipy.stats.friedmanchisquare). Kendall's W = Q / (n (k - 1))."""
    k, n = len(groups), len(groups[0])
    rank_sums = [0.0] * k
    tie_term = 0.0
    for i in range(n):
        ranks, ties = _ranks([g[i] for g in groups])
        for j in range(k):
            rank_sums[j] += ranks[j]
        tie_term += sum(t ** 3 - t for t in ties)
    q = 12 / (n * k * (k + 1)) * sum(r * r for r in rank_sums) - 3 * n * (k + 1)
    denom = 1 - tie_term / (n * (k ** 3 - k))
    if denom <= 0:
        return {"n": n, "k": k, "statistic": 0.0, "p": 1.0, "kendall_w": 0.0,
                "mean_ranks": [r / n for r in rank_sums], "note": "all blocks tied"}
    q /= denom
    return {"n": n, "k": k, "statistic": q, "p": _chi2_sf(q, k - 1), "kendall_w": q / (n * (k - 1)),
            "mean_ranks": [r / n for r in rank_sums]}
