"""Compare changes to single-label decisions on the same batch. No dependencies."""
import argparse
import json
from fractions import Fraction


def compare(total, changed, reviewed, gains, losses):
    """Count gains and losses on a subset of changed decisions only."""
    if any(type(x) is not int for x in (total, changed, reviewed, gains, losses)):
        raise ValueError("Use whole numbers.")
    if not (total > 0 and 0 <= reviewed <= changed <= total and gains >= 0
            and losses >= 0 and gains + losses <= reviewed):
        raise ValueError("Check totals, changed decisions and review counts.")
    pending = changed - reviewed
    diff = gains - losses
    lo, hi = diff - pending, diff + pending
    return dict(total=total, changed=changed, reviewed=reviewed, gains=gains,
                losses=losses, changed_both_wrong=reviewed-gains-losses,
                identical=total-changed, pending=pending, reviewed_net=diff,
                net_low=lo, net_high=hi, point_low=100*lo/total,
                point_high=100*hi/total,
                direction=("higher" if lo > 0 else "lower" if hi < 0 else
                           "equal" if hi == lo == 0 else "unresolved"),
                gain_loss_ratio=(str(Fraction(gains, losses))
                                 if not pending and losses else None))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("total", "changed", "reviewed", "gains", "losses"):
        parser.add_argument(name, type=int)
    args = parser.parse_args()
    try:
        print(json.dumps(compare(**vars(args)), indent=2))
    except ValueError as exc:
        parser.error(str(exc))
