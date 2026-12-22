"""Verify the integer columns directly, with an optional Arb cross-check."""
from hashlib import sha256
from pathlib import Path
import sys

def require(ok):
    if not ok:
        raise ArithmeticError("invalid certificate")

base = Path(__file__).resolve().parent
values = (base / "columns.hex").read_text(encoding="ascii").splitlines()
require(len(values) == 6)
L,H,A,B,C,D = [int(t,16) for t in values]
N = 1 << 2883603
limit = A+B+C+D-2
names = "L H N A B C D limit".split()
expected = (base / "expected.txt").read_text(encoding="ascii").splitlines()
for j,x in enumerate([L,H,N,A,B,C,D,limit]):
    require(expected[j] == names[j]+" "+sha256(format(x,"x").encode("ascii")).hexdigest())
require(min(L,A,B,C,D)>0 and L < H)
require(B*C - A*D == 1)
require(N*A <= B*L and H*D <= N*C)
require(L*(B+D) < N*(A+C) < H*(B+D))
q = 10**434012
require(q <= limit < 10*q)
require(limit//(10**433993) == 64716066556644988671)
print("All integer comparisons passed.")
if "--arb" in sys.argv:
    from flint import arb, ctx, fmpz
    ctx.prec = 2883584 + 192
    y = arb.const_euler().exp() * (fmpz(1)<<2883603)
    m = y.floor().unique_fmpz()
    require(m is not None)
    m = int(m.str(16),16)
    require(L < m and m+1 < H)
    print("Arb lower grid margin",m-L)
    print("Arb upper grid margin",H-m)
