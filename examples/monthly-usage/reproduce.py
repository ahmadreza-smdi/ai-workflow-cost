"""Reproduce the sample table without editing the downloaded package."""
import csv
from pathlib import Path
from usage import estimate

ROOT = Path(__file__).parent


def generate():
    for k in range(7):
        months = [("400", "100"), ("1200", "300")] * k + [("800", "200")] * (12-2*k)
        invoice = estimate(months, "150", "1000", "0.30", "0.20")
        invoice.pop("monthly")
        yield dict(busy_months=k, quiet_months=k, ordinary_months=12-2*k, **invoice)


if __name__ == "__main__":
    with (ROOT / "scenarios.csv").open(newline="", encoding="utf-8") as file:
        observed = list(csv.DictReader(file))
    expected = [{k: str(v) for k, v in r.items()} for r in generate()]
    if observed != expected:
        raise SystemExit("Check scenarios.csv against the seven generated rows")
    print("All seven scenarios match")
