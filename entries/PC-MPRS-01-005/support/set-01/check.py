"""Validate the witnesses for A006063 by integer arithmetic alone."""
from pathlib import Path
import json


def require(value, n):
    if not value:
        raise ValueError(f"Invalid certificate for {n}")


def main():
    source = Path(__file__).with_name("a006063_certificates.json")
    rows = json.loads(source.read_text(encoding="utf-8"))["records"]
    require(len(rows) == 364, "coverage")
    yes = set()
    for n, row in enumerate(rows, start=1):
        require(type(row["n"]) is int and row["n"] == n, n)
        domain = set(range(1, n + 1))
        cubes = {k**3 for k in range(1, 10) if k**3 <= 2 * n}
        require(10**3 > 2 * n, n)
        if "permutation" in row:
            perm = row["permutation"]
            require(set(row) == {"n", "permutation"}, n)
            require(len(perm) == n and all(type(a) is int for a in perm), n)
            require(set(perm) == domain, n)
            require(all(i + a in cubes for i, a in enumerate(perm, 1)), n)
            yes.add(n)
        else:
            require(set(row) == {"n", "hallLeft", "hallNeighbors"}, n)
            left, right = row["hallLeft"], row["hallNeighbors"]
            require(all(type(a) is int for a in left + right), n)
            require(set(left) <= domain and len(set(left)) == len(left), n)
            neighbors = {c - i for c in cubes for i in left} & domain
            require(neighbors == set(right) and len(neighbors) == len(right), n)
            require(len(neighbors) < len(left), n)
    expected = {7, 19, 26, 37, 44, 56, 63, 66, 68, 80, 82, 85, 87,
                98, 100, 103, 105, 110, 112, *range(115, 134), 135,
                147, 149, 150, 151, 152, 155, 156, 159, 171}
    require(yes == expected | set(range(173, 365)), "exact set")
    require(len(expected) == 48 and 172 not in yes, "offset")
    print(f"Checked {len(rows)} sizes, {len(yes)} permutations and "
          f"{len(rows)-len(yes)} strict neighbor deficits.")


if __name__ == "__main__":
    main()
