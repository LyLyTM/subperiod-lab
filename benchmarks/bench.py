"""Benchmark tables for subperiod-lab. Run: python3 -m benchmarks.bench"""

import statistics
import time
from collections import Counter
from itertools import combinations

from subperiod.core import (
    analyze, census, losing_gaps, outcome_window, tail_counts,
)


def table1():
    print("== 1. Period equality census: 1, 2, 3 moves ==")
    for k, cmax in [(1, 60), (2, 60), (3, 50)]:
        rows = census(k, cmax)
        bad = [a for a in rows if a["grundy_period"] != a["outcome_period"]]
        pre = sum(1 for a in rows if a["grundy_preperiod"] > 0)
        print(f"  {k} move(s), max<={cmax}: {len(rows)} sets, "
              f"period mismatches {len(bad)}, positive Grundy preperiod {pre}")


def table2():
    print("== 2. Three moves: extremes as max move grows ==")
    for cmax in (10, 20, 30, 40, 50):
        rows = census(3, cmax)
        mp = max(rows, key=lambda a: a["grundy_period"])
        mpre = max(rows, key=lambda a: a["grundy_preperiod"])
        frac = sum(1 for a in rows if a["grundy_preperiod"] > 0) / len(rows)
        print(f"  cmax={cmax}: n={len(rows)} max period "
              f"{mp['grundy_period']} at {mp['S']}, max preperiod "
              f"{mpre['grundy_preperiod']} at {mpre['S']} "
              f"(period {mpre['grundy_period']}), preperiod>0 frac {frac:.3f}")


def table3():
    print("== 3. Preperiod difference (Grundy - outcome), 3 moves, max<=40 ==")
    rows = census(3, 40)
    diffs = Counter(a["grundy_preperiod"] - a["outcome_preperiod"]
                    for a in rows)
    equal = diffs[0] / len(rows)
    worst = max(rows, key=lambda a: a["grundy_preperiod"]
                - a["outcome_preperiod"])
    print(f"  diff=0 frac {equal:.3f}, diff<0 count "
          f"{sum(v for d, v in diffs.items() if d < 0)}, max diff "
          f"{worst['grundy_preperiod'] - worst['outcome_preperiod']} "
          f"at {worst['S']} (preperiods {worst['grundy_preperiod']} vs "
          f"{worst['outcome_preperiod']}, period {worst['grundy_period']})")
    print(f"  diff distribution (top): {diffs.most_common(8)}")
    print(f"  preperiod > period: "
          f"{sum(1 for a in rows if a['grundy_preperiod'] > a['grundy_period'])}"
          f"/{len(rows)}")


def table4():
    print("== 4. Four and five moves: counterexamples ==")
    for k, cmax in [(4, 30), (5, 18)]:
        rows = census(k, cmax)
        bad = [a for a in rows if a["grundy_period"] != a["outcome_period"]]
        ratios = Counter(a["grundy_period"] // a["outcome_period"]
                         if a["grundy_period"] % a["outcome_period"] == 0
                         else "nondiv" for a in bad)
        print(f"  {k} moves, max<={cmax}: {len(rows)} sets, "
              f"mismatches {len(bad)} ({len(bad)/len(rows):.3%}), "
              f"period ratios {dict(sorted(ratios.items(), key=str))}")
        if bad:
            first = min(bad, key=lambda a: (a["S"][-1], sum(a["S"])))
            print(f"    smallest by (max,sum): {first['S']} Grundy "
                  f"(pre {first['grundy_preperiod']}, per "
                  f"{first['grundy_period']}) outcome (pre "
                  f"{first['outcome_preperiod']}, per "
                  f"{first['outcome_period']})")


def table5():
    print("== 5. Scaling S -> kS multiplies preperiod and period by k ==")
    for S in [(1, 4, 10), (4, 5, 10, 18), (2, 3, 7), (11, 29, 40)]:
        base = analyze(S)
        line = [f"{S} base (pre {base['grundy_preperiod']}, per "
                f"{base['grundy_period']}/{base['outcome_period']})"]
        for k in (2, 3, 5):
            a = analyze(tuple(k * s for s in S))
            ok = (a["grundy_period"] == k * base["grundy_period"]
                  and a["grundy_preperiod"] == k * base["grundy_preperiod"]
                  and a["outcome_period"] == k * base["outcome_period"]
                  and a["outcome_preperiod"] == k * base["outcome_preperiod"])
            line.append(f"k={k}: {'exact' if ok else 'MISMATCH'}")
        print("  " + "; ".join(line))


def table6():
    print("== 6. Outcome window determining g(n) on the tail, 3 moves max<=25 ==")
    dist = Counter()
    worst = (0, None)
    for S in combinations(range(1, 26), 3):
        w = outcome_window(S)
        dist[w] += 1
        if w and w > worst[0]:
            worst = (w, S)
    print(f"  window size distribution: {sorted(dist.items(), key=lambda x: (x[0] is None, x[0]))}")
    print(f"  max window {worst[0]} at {worst[1]} (max move {worst[1][-1]}); "
          f"window > max move: "
          f"{sum(1 for S in combinations(range(1, 26), 3) if (outcome_window(S) or 999) > S[-1])}")
    for S in [(1, 4, 10), (11, 29, 40), (16, 23, 40), (4, 6, 11, 14)]:
        print(f"  {S}: window {outcome_window(S)}")


def table7():
    print("== 7. Tail structure, 3 moves max<=30: value counts, losing gaps ==")
    dens = {v: [] for v in range(4)}
    eq01 = 0
    rows = census(3, 30)
    gapmax = (0, None)
    for a in rows:
        counts = tail_counts(a["S"])
        per = a["grundy_period"]
        for v in range(4):
            dens[v].append(counts.get(v, 0) / per)
        eq01 += counts.get(0, 0) == counts.get(1, 0)
        mg = max(losing_gaps(a["S"]))
        if mg > gapmax[0]:
            gapmax = (mg, a["S"])
    for v in range(4):
        print(f"  value {v}: mean density {statistics.mean(dens[v]):.4f}, "
              f"range [{min(dens[v]):.4f}, {max(dens[v]):.4f}]")
    print(f"  count(0)==count(1) in period: {eq01}/{len(rows)}")
    print(f"  max losing gap {gapmax[0]} at {gapmax[1]}")


def table8():
    print("== 8. Families and extremes ==")
    print("  (1,4,5m): m, Grundy (pre,per), outcome (pre,per)")
    for m in range(1, 13):
        a = analyze((1, 4, 5 * m))
        print(f"    m={m}: ({a['grundy_preperiod']},{a['grundy_period']}) "
              f"({a['outcome_preperiod']},{a['outcome_period']})")
    for S in [(11, 29, 40), (16, 23, 40), (3, 7, 10), (9, 20, 23)]:
        a = analyze(S)
        print(f"  {S}: Grundy (pre {a['grundy_preperiod']}, per "
              f"{a['grundy_period']}), outcome (pre "
              f"{a['outcome_preperiod']}, per {a['outcome_period']})")


if __name__ == "__main__":
    t0 = time.time()
    for fn in (table1, table2, table3, table4, table5, table6, table7,
               table8):
        fn()
    print(f"total {time.time() - t0:.1f}s")
