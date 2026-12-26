"""Recheck this extracted book of certificates, offline, with standard-library Python."""

import json
from math import comb
from pathlib import Path
import subprocess
import sys


def main():
    base = Path(__file__).resolve().parent
    def result(script, *args):
        return json.loads(subprocess.check_output([sys.executable, "-B", "-s", str(base / script), *map(str, args)], cwd=base))

    certificates = result("verify.py")
    assert certificates == json.loads((base / "certificates.json").read_bytes())
    validation = result("crosscheck.py")
    assert validation == json.loads((base / "crosscheck.json").read_bytes())
    assert len(certificates) == 11
    for k, n in [(5, 2 * 10**120), (6, 2 * 10**120), (6, 2 * 10**120 + 1)]:
        c = next(c for c in certificates if (c["terms"], c["zeros"]) == (k, n))
        assert 2 * c["lattice_count"] + (c["family"] == "odd") == n
    for k, n, m in [(5, 12, 18), (6, 20, 59), (6, 27, 173), (100, 27, 173)]:
        c, = result("verify.py", "--terms", k, "--zeros", n)
        assert (c["frequency"], len(c["coefficient_table"])) == (m, k)
    # The q-th derivative at the origin is a polynomial in i*m.
    elementary = [(-2,2,1),(-1,1,-2),(0,0,2),(1,1,-2),(2,2,1)]
    derivatives = [[comb(q,h)*sum(c*a**(q-h)*b**h for a,b,c in elementary)
                    for h in range(q+1)] for q in range(4)]
    assert derivatives == [[0],[0,0],[4,0,4],[0,36,0,12]]
    cases = result("exceptions.py")
    assert cases == json.loads((base / "exception_certificates.json").read_bytes())
    assert [j["terms"] for j in cases] == [27,125]
    assert [len(j["exceptional_real_frequencies"]) for j in cases] == [3,6]
    print("Matched eleven certificates, two exceptional examples and the derivative test.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    main()
