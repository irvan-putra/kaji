#!/usr/bin/env python3
"""How many votes a twelve-model text-to-speech arena needs before its ranking means anything.

The page at site/tts-arena/ says ±20 Elo costs about 1,600 votes a model, and that
at that point a pair 50 Elo apart is ordered correctly 91 times in 100. Those are
claims about a fit, so they are made by running the fit rather than by quoting a
rule of thumb. This script does it the way the arena does:

  * Bradley-Terry strengths by MM iteration, with the same two-game prior the
    arena uses so an undefeated model cannot rate at infinity;
  * ratings on the 1500 scale, with intervals from the observed information
    (the arena bootstraps instead, which lands in the same place);
  * twelve competitors spread like the top twelve on TTS Arena V2 on
    25 December 2026, paired uniformly at random, which is how the arena picks.

Each row of the table uses SEED + that row's vote count as its own seed, so any
single row reproduces on its own. The whole table, as printed on the page:

    python3 tools/tts_arena_votes.py

It runs in a few seconds and needs nothing outside the standard library.
"""

from __future__ import annotations

import math
import random
import statistics

# The true strengths are unknown, which is the whole point of an arena. The
# simulation starts from a spread shaped like the live board: the top twelve Elo
# ratings on TTS Arena V2, read on 25 December 2026.
TRUE_RATINGS = (1690, 1626, 1584, 1583, 1564, 1557, 1552, 1542, 1541, 1529, 1528, 1490)

MODELS = tuple(f"model-{i}" for i in range(len(TRUE_RATINGS)))
SEED = 999
RUNS = 100
COUNTS = (600, 1200, 2400, 4800, 9600, 19200, 38400)

PRIOR_GAMES = 2.0
SCALE = 400 / math.log(10)
Z95 = 1.96
CLOSE_PAIR = 60.0


def fit(
    outcomes: list[tuple[str, str]],
    models: tuple[str, ...] = MODELS,
    prior: float = PRIOR_GAMES,
    iterations: int = 200,
    tolerance: float = 1e-10,
) -> list[float]:
    """Bradley-Terry strengths in log-ability, mean-centred over every model."""
    index = {name: position for position, name in enumerate(models)}
    size = len(models)
    wins = [0.0] * size
    games = [[0.0] * size for _ in range(size)]
    for winner, loser in outcomes:
        i, j = index[winner], index[loser]
        wins[i] += 1.0
        games[i][j] += 1.0
        games[j][i] += 1.0
    if not any(any(row) for row in games):
        return [0.0] * size

    theta = [0.0] * size
    for _ in range(iterations):
        moved = theta[:]
        for i in range(size):
            successes = wins[i] + prior / 2.0
            exposure = prior / (1.0 + math.exp(-theta[i]))
            for j in range(size):
                if games[i][j]:
                    exposure += games[i][j] / (1.0 + math.exp(-(theta[i] - theta[j])))
            moved[i] = math.log(successes) - math.log(exposure)
        centre = statistics.fmean(moved)
        moved = [value - centre for value in moved]
        converged = (
            max(abs(a - b) for a, b in zip(moved, theta, strict=True)) < tolerance
        )
        theta = moved
        if converged:
            break
    return theta


def half_widths(
    outcomes: list[tuple[str, str]],
    theta: list[float],
    models: tuple[str, ...] = MODELS,
    prior: float = PRIOR_GAMES,
) -> list[float]:
    """95% half-width of each rating in Elo, from the observed information."""
    index = {name: position for position, name in enumerate(models)}
    size = len(models)
    games = [[0.0] * size for _ in range(size)]
    for winner, loser in outcomes:
        i, j = index[winner], index[loser]
        games[i][j] += 1.0
        games[j][i] += 1.0
    if sum(1 for row in games if any(row)) < 2:
        return [math.inf] * size

    information = [[0.0] * size for _ in range(size)]
    for i in range(size):
        for j in range(i + 1, size):
            if games[i][j]:
                share = 1.0 / (1.0 + math.exp(-(theta[i] - theta[j])))
                weight = games[i][j] * share * (1.0 - share)
                information[i][i] += weight
                information[j][j] += weight
                information[i][j] -= weight
                information[j][i] -= weight
        share = 1.0 / (1.0 + math.exp(-theta[i]))
        information[i][i] += prior * share * (1.0 - share)

    # One degree of freedom is fixed by centring, so the last row and column go.
    kept = size - 1
    inverse = _invert([row[:kept] for row in information[:kept]])
    variances = [inverse[i][i] for i in range(kept)] + [0.0]
    return [Z95 * math.sqrt(max(value, 0.0)) * SCALE for value in variances]


def _invert(matrix: list[list[float]]) -> list[list[float]]:
    """Gauss-Jordan inverse of a small square matrix."""
    size = len(matrix)
    work = [
        matrix[row][:] + [1.0 if row == column else 0.0 for column in range(size)]
        for row in range(size)
    ]
    for column in range(size):
        pivot = max(range(column, size), key=lambda row: abs(work[row][column]))
        work[column], work[pivot] = work[pivot], work[column]
        divisor = work[column][column]
        work[column] = [value / divisor for value in work[column]]
        for row in range(size):
            if row != column and work[row][column]:
                factor = work[row][column]
                work[row] = [
                    a - factor * b for a, b in zip(work[row], work[column], strict=True)
                ]
    return [row[size:] for row in work]


def votes(total: int, runs: int = RUNS, seed: int = SEED) -> list[tuple[str, str]]:
    """One simulated board: `total` votes between uniformly drawn pairs."""
    rng = random.Random(seed + total)
    outcomes = []
    for _ in range(total):
        first, second = rng.sample(range(len(TRUE_RATINGS)), 2)
        chance = 1.0 / (
            1.0 + 10 ** ((TRUE_RATINGS[second] - TRUE_RATINGS[first]) / 400.0)
        )
        winner, loser = (first, second) if rng.random() < chance else (second, first)
        outcomes.append((MODELS[winner], MODELS[loser]))
    return outcomes


def row(
    total: int, runs: int = RUNS, seed: int = SEED
) -> tuple[int, float, float, float]:
    """Mean half-width, how often the top model is right, how often a close pair is."""
    truth = sorted(range(len(TRUE_RATINGS)), key=lambda i: -TRUE_RATINGS[i])
    close = [
        (i, j)
        for i in range(len(TRUE_RATINGS))
        for j in range(i + 1, len(TRUE_RATINGS))
        if abs(TRUE_RATINGS[i] - TRUE_RATINGS[j]) <= CLOSE_PAIR
    ]
    widths: list[float] = []
    top_right = 0
    pairs_right = 0
    pairs_seen = 0
    for run in range(runs):
        outcomes = votes(total, seed=seed + run)
        theta = fit(outcomes)
        bounds = half_widths(outcomes, theta)
        elo = [1500.0 + SCALE * value for value in theta]
        widths.extend(bounds)
        order = sorted(range(len(MODELS)), key=lambda i: -(elo[i] - bounds[i]))
        top_right += 1 if order[0] == truth[0] else 0
        for i, j in close:
            pairs_right += (
                1 if (elo[i] - elo[j]) * (TRUE_RATINGS[i] - TRUE_RATINGS[j]) > 0 else 0
            )
            pairs_seen += 1
    return (
        total,
        statistics.fmean(widths),
        top_right / runs,
        pairs_right / pairs_seen,
    )


def table(rows: list[tuple[int, float, float, float]]) -> str:
    """The rows as the page prints them."""
    lines = [
        "votes   per model   95% interval   top model right   a 50-Elo pair ordered right",
    ]
    for total, width, top, pairs in rows:
        lines.append(
            f"{total:>6,}   {total / 6:>9,.0f}   {width:>12.0f}   "
            f"{top:>15.0%}   {pairs:>31.0%}"
        )
    return "\n".join(lines)


def main(counts: tuple[int, ...] = COUNTS) -> int:
    """Print the table for every vote count on the page."""
    print(table([row(total) for total in counts]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
