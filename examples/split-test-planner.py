"""Plan an A/B test, or make sense of one that has finished.

Before:  python split-test-planner.py plan --rate 0.04 --lift 0.25 --visitors 3000
After:   python split-test-planner.py read --a 120/3000 --b 156/3000
Sample:  python split-test-planner.py

--rate      the conversion rate you have now
--lift      the smallest relative gain you care about (0.25 turns 4% into 5%)
--visitors  everyone who visits the page in a month

The method is a two-sided test with a normal approximation, and it assumes that
half the visitors see each version. Needs only Python itself.
"""
import argparse
import math
import random
import sys
from statistics import NormalDist

BELL = NormalDist()
WEEKS_PER_MONTH = 52 / 12
LONGEST_TEST = 8  # weeks


def people_needed(now: float, lift: float, false_alarm: float = 0.05, power: float = 0.8) -> int:
    """People each version must be shown to for a rise from now to now * (1 + lift)."""
    hoped = now * (1 + lift)
    if not (0 < now < 1 and 0 < hoped < 1) or now == hoped:
        raise ValueError("The lift must not be zero, and both rates must lie between 0 and 1")
    middle = (now + hoped) / 2
    if_equal = BELL.inv_cdf(1 - false_alarm / 2) * math.sqrt(2 * middle * (1 - middle))
    if_different = BELL.inv_cdf(power) * math.sqrt(now * (1 - now) + hoped * (1 - hoped))
    return math.ceil((if_equal + if_different) ** 2 / (hoped - now) ** 2)


def lift_you_could_see(now: float, people: int) -> float:
    """The smallest relative lift this many people per version would reveal."""
    too_small, enough = 1e-4, (0.999 - now) / now
    if people_needed(now, enough) > people:
        return float("inf")
    for _ in range(60):  # halve the gap until it no longer matters
        guess = (too_small + enough) / 2
        if people_needed(now, guess) <= people:
            enough = guess
        else:
            too_small = guess
    return enough


def weigh_up(acts_a: int, seen_a: int, acts_b: int, seen_b: int, level: float = 0.95) -> dict:
    """Two-proportion z-test, with an interval for B's rate minus A's."""
    rate_a, rate_b = acts_a / seen_a, acts_b / seen_b
    gap = rate_b - rate_a
    joint = (acts_a + acts_b) / (seen_a + seen_b)
    joint_error = math.sqrt(joint * (1 - joint) * (1 / seen_a + 1 / seen_b))
    p = 2 * (1 - BELL.cdf(abs(gap) / joint_error)) if joint_error else 1.0
    gap_error = math.sqrt(rate_a * (1 - rate_a) / seen_a + rate_b * (1 - rate_b) / seen_b)
    reach = BELL.inv_cdf(0.5 + level / 2) * gap_error
    return {"rate_a": rate_a, "rate_b": rate_b, "gap": gap, "p": p, "from": gap - reach, "to": gap + reach}


def show_plan(rate: float, lift: float, visitors: float) -> None:
    each = people_needed(rate, lift)
    weekly = visitors / WEEKS_PER_MONTH
    weeks = math.ceil(2 * each / weekly)
    print(f"  To tell {rate:.2%} from {rate * (1 + lift):.2%} you need {each:,} people per version ({2 * each:,} altogether)")
    print(f"  With {visitors:,.0f} visitors a month, allow about {weeks} weeks")
    if weeks <= 2:
        print("  Advice: go ahead, and let it run for two whole weeks so each weekday is covered.")
        return
    if weeks <= LONGEST_TEST:
        print("  Advice: go ahead, and wait for the end before you judge it.")
        return
    print("  Advice: skip the test, it would take too long. Repair obvious faults, then compare before with after.")
    visible = lift_you_could_see(rate, int(weekly * LONGEST_TEST / 2))
    if visible < float("inf"):
        print(f"  Even {LONGEST_TEST} weeks would only reveal a lift of roughly {visible:.0%} or larger.")


def split_result(text: str) -> tuple[int, int]:
    """Turn '120/3000' into (120, 3000)."""
    try:
        acts, seen = (int(part) for part in text.split("/"))
    except ValueError:
        acts, seen = -1, 0
    if seen < 1 or not 0 <= acts <= seen:
        raise ValueError("Give each version as conversions/visitors, such as 120/3000")
    return acts, seen


def show_result(version_a: str, version_b: str) -> None:
    (acts_a, seen_a), (acts_b, seen_b) = split_result(version_a), split_result(version_b)
    found = weigh_up(acts_a, seen_a, acts_b, seen_b)
    print(f"  Version A {found['rate_a']:.2%}, version B {found['rate_b']:.2%}, gap {100 * found['gap']:+.2f} points")
    print(f"  The true gap is probably from {100 * found['from']:+.2f} to {100 * found['to']:+.2f} points"
          f" (95% interval, p = {found['p']:.3f})")
    if min(acts_a, acts_b, seen_a - acts_a, seen_b - acts_b) < 10:
        print("  Careful: one of the groups is under 10, too few for this method to be trusted.")
    if found["p"] < 0.05:
        print("  Luck alone is an unlikely cause, provided you set the sample size beforehand.")
    else:
        print("  No clear answer. This could be a loss, a gain, or a gain too slight to detect.")


def self_check() -> None:
    assert people_needed(0.05, 0.2) == 8158
    assert abs(lift_you_could_see(0.05, 8158) - 0.2) < 0.001
    assert weigh_up(100, 1000, 100, 1000)["p"] == 1.0
    # Play out 2,000 tests in which 10% truly becomes 13%. Around 80% ought to notice.
    dice, each = random.Random(4), people_needed(0.10, 0.3)

    def simulate(rate: float) -> int:
        acts = round(dice.gauss(each * rate, math.sqrt(each * rate * (1 - rate))))
        return min(each, max(0, acts))

    noticed = sum(weigh_up(simulate(0.10), each, simulate(0.13), each)["p"] < 0.05 for _ in range(2000))
    assert 0.77 < noticed / 2000 < 0.83, noticed


def main() -> None:
    parser = argparse.ArgumentParser(description="Plan an A/B test or interpret its result.")
    jobs = parser.add_subparsers(dest="job")
    before = jobs.add_parser("plan")
    for option in ("--rate", "--lift", "--visitors"):
        before.add_argument(option, type=float, required=True)
    after = jobs.add_parser("read")
    for option in ("--a", "--b"):
        after.add_argument(option, required=True)
    chosen = parser.parse_args()
    if chosen.job == "plan":
        show_plan(chosen.rate, chosen.lift, chosen.visitors)
    elif chosen.job == "read":
        show_result(chosen.a, chosen.b)
    else:
        print("A page with plenty of visitors (invented figures)")
        show_plan(0.04, 0.25, 12000)
        print("A page with few visitors (invented figures)")
        show_plan(0.04, 0.25, 1500)
        print("A finished test (invented figures)")
        show_result("120/3000", "156/3000")


if __name__ == "__main__":
    self_check()
    try:
        main()
    except (ValueError, ZeroDivisionError) as problem:
        sys.exit(f"Cannot do that: {problem}")
