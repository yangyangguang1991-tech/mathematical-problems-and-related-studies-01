"""Recompute all stages of the local residue-lift certificate."""
import json
from pathlib import Path
import sieve


def main():
    record = json.loads(Path(__file__).with_name("certificate.json").read_text(encoding="utf-8"))
    rows = record if isinstance(record, list) else record["sieves"]
    if not rows or len(set(r["p"] for r in rows)) != len(rows):
        raise ValueError("Expected distinct moduli.")
    total = 0
    for row in rows:
        p = row["p"]
        actual = sieve.solve(p)
        if actual != row or actual["unresolved"]:
            raise ArithmeticError(f"Mismatch or unresolved case at {p}")
        total += sum(stage[1] for stage in actual["stages"])
        print(f"Matched modulus {p}", flush=True)
    if isinstance(record, dict) and total != record["items"]:
        raise ArithmeticError("Incorrect stage count")
    print(f"Matched {len(rows)} moduli and {total} stage inputs.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    main()
