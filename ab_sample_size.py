#!/usr/bin/env python3
"""A/B test sample size and run time. Standard library only (Python 3.8+).

  ab_sample_size.py 2 3 --per-day 600
      baseline 2%, you want to detect 3%, 600 visitors a day across the WHOLE test
  ab_sample_size.py 2 3 --per-day 600 --variants 2
      two variants against one control

Reading results (confidence interval, exact p-value, split check) is in the full kit:
https://misatrangro.gumroad.com/l/ab-test-kit
"""
import argparse, math
from statistics import NormalDist
N = NormalDist()
def sample_size(p1, p2, variants=1):
    """Per arm: (rule of thumb, full formula at 95% confidence and 80% power)."""
    p, d = (p1 + p2) / 2, abs(p1 - p2)
    za, zb = N.inv_cdf(1 - 0.05 / variants / 2), N.inv_cdf(0.8)
    full = (za * math.sqrt(2 * p * (1 - p)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / d ** 2
    return math.ceil(16 * p * (1 - p) / d ** 2), math.ceil(full)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("baseline", type=float, help="current conversion rate, in percent")
    ap.add_argument("target", type=float, help="rate you want to be able to detect, in percent")
    ap.add_argument("--per-day", type=float, help="visitors per day across the whole test")
    ap.add_argument("--variants", type=int, default=1)
    x = ap.parse_args()
    if x.variants < 1: ap.error("--variants must be 1 or more")
    if x.baseline == x.target or not (0 < x.baseline < 100 and 0 < x.target < 100):
        ap.error("the two rates must differ and sit between 0 and 100 (percent)")
    quick, full = sample_size(x.baseline / 100, x.target / 100, x.variants)
    print(f"Per arm: ~{quick:,} (rule of thumb) · {full:,} (full formula, {x.variants} variant(s))")
    if x.per_day:
        t = math.ceil(max(quick, full) * (x.variants + 1) / x.per_day); t7 = max(7, math.ceil(t / 7) * 7)
        print(f"Needs {t} days -> run {t7} days (whole weeks)" +
              (" -> too long: measure one step earlier, or test a bigger change" if t7 > 28 else ""))
if __name__ == "__main__": main()
