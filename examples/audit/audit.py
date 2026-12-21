"""Review a batch using aggregate counts. Python 3.10+ and standard library only."""
import argparse
import json


def audit(n, k, t, s, x, *, random_sample=False):
    """Review all k priority cases and s other distinct cases, flagging t and x."""
    if any(type(y) is not int or y < 0 for y in (n, k, t, s, x)):
        raise ValueError("Use nonnegative integer counts.")
    if not n or not k + s or k + s > n or t > k or x > s:
        raise ValueError("Review 1 to N distinct cases. Check both flag counts.")
    if type(random_sample) is not bool:
        raise ValueError("Confirm the sampling method with a boolean.")
    found = t + x
    unseen = n - k - s
    if not unseen:
        estimate, basis = found / n, "census"
    elif s and random_sample:
        estimate, basis = (t + (n - k) * x / s) / n, "simple_random_remainder"
    else:
        estimate, basis = None, "bounds_only"
    return dict(reviewed=k + s, found=found, unseen=unseen,
                reviewed_rate=found / (k + s), lower=found / n,
                upper=(found + unseen) / n, estimated_rate=estimate, basis=basis)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("total", "priority", "priority_flags", "other", "other_flags"):
        parser.add_argument(key, type=int)
    parser.add_argument("--random", action="store_true",
                        help="Other cases were sampled uniformly without replacement "
                             "from the entire remainder after fixing priority cases.")
    a = parser.parse_args()
    try:
        result = audit(a.total, a.priority, a.priority_flags, a.other, a.other_flags,
                       random_sample=a.random)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
