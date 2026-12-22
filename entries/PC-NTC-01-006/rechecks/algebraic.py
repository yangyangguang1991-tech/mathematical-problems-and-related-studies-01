"""Check the eight algebraic witnesses and the projected fiber totals."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
root = Path(__file__).resolve().parents[1] / "models"
sys.path.insert(0,str(root))
from hermite import hermite_count
from verify import Field, read, SIZES, model

def divides(h, d):
    a = h.copy()
    while len(a) >= len(d):
        off, c = len(a)-len(d), a[-1]
        for j,u in enumerate(d):
            a[off+j] -= c*u
        a.pop()
    return not any(a)

def irreducible(h):
    # A reducible monic cubic, quartic or quintic has an integral monic
    # factor of degree 1 or 2. Each root is bounded by the Cauchy bound.
    assert 3 <= len(h)-1 <= 5 and h[-1]==1 and abs(h[0])==1
    m = 2*(1+max(map(abs,h[:-1])))
    for c in (-1,1):
        assert not divides(h,[c,1])
        for b in range(-m,m+1):
            assert not divides(h,[c,b,1])

expected = [[(75,107,60,59)],[(87,125,64,63)],[(79,113,60,59)]*2,
            [(88,131,68,67),(94,137,68,67)],[(59,85,52,51)]*2]
total = tests = fibers = 0
for g in read(root/"peer/peer_rank.json"):
    group = g["group"]
    data = read(root/f"roots_{group}.json")
    total += sum(r["positive_real_pairs"] for r in data["above_bound"])
    tests += len(data["real_root_tests"])
    fibers += data["projected_fibers"]
    sizes = []
    for row in g["maximizers"]:
        h = list(map(int,row["field"]))
        x = list(map(int,row["X"]))
        y = list(map(int,row["Y"]))
        assert h==row["h"] and x==[0,1]
        irreducible(h)
        assert hermite_count(h,[[-a for a in y],[1]])==1
        k = Field(h)
        sizes.append(k.image_sizes(list(map(tuple,model(group)["exponents"])),k.embed(x),k.embed(y)))
        print("Family",group,"ascending h and y",h,y,sizes[-1])
    assert sorted(sizes)==expected[group-1]
assert (fibers, tests, total)==(61399,2995,709)
print("Retained fibers, trace calculations and positive pairs",fibers,tests,total)
