"""Integer bounds for the classes after the Mersenne multipliers.

Run from the entry folder with assertions enabled. Both support files
are local and use only integer or Fraction arithmetic in these tests.
"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"support"/"set-01"))
from small import generate,verify,Vfloor,S,forward
from finite import count

def medium():
    hard = []
    total = 0
    for q in range(65,65536,2):
        if q&(q+1)==0:
            continue
        total += 1
        scale = 100000
        a = isqrt(scale*scale//2)+1+isqrt(scale*scale//q)+1
        assert a < scale
        # 2 q (a/scale)^(2T) < 256^-2
        t = 1
        A, B = 2*q*256**2*a*a, scale*scale
        while A>=B:
            A *= a*a
            B *= scale*scale
            t += 1
        s = 1
        for i in range(1,t):
            s = (s*2)%q
            if s != 1:
                continue
            if 1024*q*(t-i) >= 1<<i:
                hard.append((q,t))
            break
    print("Intermediate range", total,len(hard))
    states = nonzero = 0
    for q,t in hard:
        row = count(q,t)
        states += row['nodes']
        num = q*row['num']
        if num:
            print(q,t,row['num'],row['nodes'],flush=True)
            nonzero += 1
        if q==91:
            assert num*10000 < 56<<t
        else:
            assert num*1024 < 1<<t, q
    assert (total,len(hard),states,nonzero)==(32726,122,21817991,6)
    print("Total expanded",states,"nonzero",nonzero,flush=True)

def upper(q,K,depth):
    rows=generate(q,K)
    base,tests=verify(q,K,rows)
    u={(h,D):v for h,D,v in rows}
    u[0,0]=S
    def tree(h,D,j):
        if not D:
            return (K*S)<<j
        if not j:
            return min(S,Vfloor(q,h,D)+1)+K*u.get((h,D),0)
        return tree(*forward(q,h,D,0),j-1)+tree(*forward(q,h,D,1),j-1)
    val=F(q*tree(0,1,depth),K*S*(1<<depth))
    print(q,K,depth,len(rows),tests,(val*10**9).__ceil__(),flush=True)
    return val

params={9:(80,12),11:(160,16),13:(130,16),17:(120,16),21:(88,14),51:(120,20)}
caps={9:F(49,2000),21:F(114,1000),51:F(2539,100000)}
def small_bounds():
    for q in range(9,64,2):
        if q&(q+1)==0:
            continue
        k,depth=params.get(q,(70,15))
        bound=upper(q,q*k,depth)
        assert bound < caps.get(q,F(1,200)),q
        if q not in (9,17,21,51):
            assert bound*5000<q,q

def prefixes():
    # Exhaust the non-Mersenne candidates at times up to thirteen.
    possible={q for r in range(2,12) for q in range(5,1<<r,2)
              if q&(q+1) and (2**r-1)%q==0}
    positive={q:count(q,13)['first'] for q in sorted(possible)}
    print("Non-Mersenne through thirteen:",{q:v for q,v in positive.items() if v})
    assert {q for q in positive if positive[q]}=={5,9,17,21,51}
    leaders=(5,9,17,21,51,91)
    exact={}
    for q in leaders:
        t=28 if q in (5,9,21,51) else 20
        first=dict(count(q,t)['first'])
        vals=[F(0)]
        for i in range(1,t+1):
            vals.append(vals[-1]+F(first.get(i,0),2**i))
        exact[q]=vals
        print("Prefix",q,sorted(first.items()),flush=True)
    for q in range(11,64,2):
        if q&(q+1) and q not in leaders:
            assert F(count(q,20)['num'],1<<20)<F(1,8192)
    for n in range(11,29):
        p={q:v[min(n,len(v)-1)] for q,v in exact.items()}
        a=(21,51,9,5) if n<20 else (21,51,5,9) if n<25 else (21,5,51,9)
        if n<17:
            assert 5*p[5]>91*p[91]
        if n==11:
            assert p[5]==p[51]
        else:
            assert p[5]>p[51]
        b=(21,9,5) if n<13 else (21,5,9) if n<27 else (5,21,9)
        assert all(x*p[x]>y*p[y] for x,y in zip(a,a[1:]))
        assert all(p[x]>p[y] for x,y in zip(b,b[1:]))
    assert 5*exact[5][25] > caps[51]
    assert 51*exact[51][11] > caps[9]
    assert 9*exact[9][14] > F(1,100)
    assert 5*exact[5][14] > F(1,200)
    assert 5*exact[5][17] > F(1,100)
    assert exact[5][27] > caps[21]/21
    assert exact[21][8] > caps[9]/9
    assert exact[9][11] > caps[51]/51
    assert exact[51][11] > F(1,200*17)
    assert exact[17][20] > F(1,5000)
    assert exact[17][13] == F(1,8192)
    assert 7*count(7,12)['num']==7*413 and count(3,6)['num']==18
    assert count(7,4)['num']==1
    print("Prefix comparisons passed")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    prefixes()
    small_bounds()
    medium()
