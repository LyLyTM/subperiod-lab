"""Subtraction games: outcome vs Grundy eventual periods.

A subtraction game with finite subtraction set S has Grundy sequence
g(0)=0, g(n)=mex{g(n-s) : s in S, s<=n}, and outcome sequence
o(n)=1 if g(n)>0 else 0 (win/lose for the player to move).  Both are
eventually periodic because the window of the last max(S) Grundy values
is a finite state that determines the future.

This module computes, exactly, the least eventual period and the least
preperiod of both sequences, by detecting the first repeated window
state and then minimising period (over divisors of the detected period)
and preperiod.  An independent oracle verifies a claimed
(preperiod, period) pair against a long directly-computed sequence:
the tail must be periodic with that period, no smaller period may fit
the tail, and the preperiod may not be shortened.
"""

from itertools import combinations


def _check(S):
    S = tuple(sorted(set(S)))
    if not S or S[0] <= 0:
        raise ValueError("subtraction set must be nonempty positive integers")
    return S


def grundy_sequence(S, N):
    """Grundy values g(0..N) by direct mex DP."""
    S = _check(S)
    g = [0] * (N + 1)
    for n in range(1, N + 1):
        seen = {g[n - s] for s in S if s <= n}
        m = 0
        while m in seen:
            m += 1
        g[n] = m
    return g


def _extend(S, g, N):
    while len(g) <= N:
        n = len(g)
        seen = {g[n - s] for s in S if s <= n}
        m = 0
        while m in seen:
            m += 1
        g.append(m)
    return g


def _minimise(seq, start, period):
    """Least eventual period (a divisor of `period`) and least preperiod,
    given seq[start:] is `period`-periodic and seq is long enough."""
    p = period
    for d in range(1, period + 1):
        if period % d == 0 and all(
            seq[i] == seq[i + d] for i in range(start, start + period)
        ):
            p = d
            break
    s = start
    while s > 0 and seq[s - 1] == seq[s - 1 + p]:
        s -= 1
    return s, p


def analyze(S):
    """Return dict with least preperiod/period of Grundy and outcome
    sequences, plus the Grundy sequence long enough to cover
    preperiod + 2*period + max(S)."""
    S = _check(S)
    c = S[-1]
    g = [0]
    seen = {}
    n = 1
    while True:
        if n >= c:
            state = tuple(g[n - c:n])
            if state in seen:
                start, period = seen[state], n - seen[state]
                break
            seen[state] = n
        _extend(S, g, n)
        n += 1
    _extend(S, g, start + 2 * period + c + 5)
    g_pre, g_per = _minimise(g, start, period)
    outcome = [1 if x else 0 for x in g]
    o_pre, o_per = _minimise(outcome, start, period)
    return {
        "S": S,
        "grundy_preperiod": g_pre,
        "grundy_period": g_per,
        "outcome_preperiod": o_pre,
        "outcome_period": o_per,
        "grundy": g,
    }


def verify_period_claim(S, preperiod, period, which="grundy"):
    """Independent oracle: check (preperiod, period) is exactly the least
    eventual period/preperiod of the chosen sequence, using only a long
    directly-computed sequence (no window-state machinery)."""
    S = _check(S)
    # Long enough that a smaller eventual period or shorter preperiod
    # would show a counterexample: three full claimed periods past the
    # preperiod, plus slack.
    N = preperiod + 4 * period + 2 * S[-1] + 10
    g = grundy_sequence(S, N)
    seq = g if which == "grundy" else [1 if x else 0 for x in g]
    # Tail is period-periodic.
    for i in range(preperiod, N - period):
        if seq[i] != seq[i + period]:
            return False
    # No smaller period fits the tail.
    for d in range(1, period):
        if all(seq[i] == seq[i + d] for i in range(preperiod, N - d)):
            return False
    # Preperiod cannot be shortened.
    if preperiod > 0 and seq[preperiod - 1] == seq[preperiod - 1 + period]:
        return False
    return True


def census(k, cmax):
    """Analyze every k-move subtraction set with max move <= cmax."""
    return [analyze(S) for S in combinations(range(1, cmax + 1), k)]


def outcome_window(S):
    """Smallest w such that the outcome window o(n-w+1..n) determines
    g(n) for every n in the eventual tail (two full periods checked).
    Returns None if no w <= 200 works."""
    a = analyze(S)
    g = _extend(a["S"], list(a["grundy"]),
                a["grundy_preperiod"] + 2 * a["grundy_period"] + 220)
    outcome = [1 if x else 0 for x in g]
    start, per = a["grundy_preperiod"], a["grundy_period"]
    for w in range(1, 201):
        table = {}
        ok = True
        for n in range(start + w, start + w + 2 * per):
            key = tuple(outcome[n - w + 1:n + 1])
            if key in table and table[key] != g[n]:
                ok = False
                break
            table[key] = g[n]
        if ok:
            return w
    return None


def tail_counts(S):
    """Counts of each Grundy value in one eventual period."""
    a = analyze(S)
    tail = a["grundy"][a["grundy_preperiod"]:
                        a["grundy_preperiod"] + a["grundy_period"]]
    counts = {}
    for x in tail:
        counts[x] = counts.get(x, 0) + 1
    return counts


def losing_gaps(S):
    """Gaps between consecutive losing positions in one eventual period
    (cyclically)."""
    a = analyze(S)
    tail = a["grundy"][a["grundy_preperiod"]:
                        a["grundy_preperiod"] + a["grundy_period"]]
    pos = [i for i, x in enumerate(tail) if x == 0]
    if not pos:
        return []
    gaps = [pos[i + 1] - pos[i] for i in range(len(pos) - 1)]
    gaps.append(pos[0] + len(tail) - pos[-1])
    return gaps
