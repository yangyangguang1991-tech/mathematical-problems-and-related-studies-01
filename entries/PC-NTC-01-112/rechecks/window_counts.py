"""Check the classifications, window table and bilateral examples. Standard library."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")

def completions(points):
    ans = set()
    for left, right in combinations(points, 2):
        if (left + right) % 2:
            continue
        m = (left + right) // 2
        q = {m, *points, *(2*m - p for p in points)}
        if len(q) == 5:
            A, B, C, D, E = sorted(q)
            if (m-B) % 2 == 0 and (m-A) % 2 == 1:
                ans.add(tuple(q - set(points)))
    assert len(ans) <= 1
    return bool(ans)

def counts(limit):
    vals = [[0]*5 for _ in range(limit+1)]
    for d in range(3, limit):
        for p, q in combinations(range(1, d), 2):
            u,v,w = p,q-p,d-q
            forward = bool((v%2 and w%2==0) or (v%2==0 and u%2 and w%2 and u<w))
            back = bool((v%2 and u%2==0) or (v%2==0 and u%2 and w%2 and w<u))
            double = bool(v%2==0 and (u%2 or w%2) and not completions([0,p,q,d]))
            same = bool(v%2==0 and u==w and u%2)
            diff = forward or back or double
            total = forward + back + double + same - (forward and back and u==w)
            assert 0 <= total <= 2
            allowed = not ((u%2==v%2==w%2) or (v%2==0 and (u==v and w%2 or v==w and u%2)))
            assert (total>0) == allowed
            assert bool(diff) == (allowed and not (same and v%4==0))
            for i,c in enumerate((forward,allowed,diff,same and not diff,total==2)):
                vals[d][i] += c
    return vals

def coeff(N):
    a = [int(i==5)-int(i==6)+2*int(i==8)+2*int(i==9) for i in range(N+1)]
    for step in (1,1,1,4,4):
        for j in range(step,N+1):
            a[j] += a[j-step]
    return a

def windows():
    vals,ratios = counts(96),coeff(96)
    for X in range(97):
        columns = [sum((X-d)*vals[d][j] for d in range(X)) for j in range(5)]
        assert columns[4] == ratios[X]
        N = X-7
        q = N//4
        direct = sum((N-4*k+1)*(k+1) for k in range(q+1)) if N>=0 else 0
        assert columns[3] == columns[1]-columns[2] == direct
        if N>=0:
            assert 6*direct == (q+1)*(q+2)*(3*N-8*q+3)
        if X in (7,16,32,64,96):
            print("window",X,*columns)

def bilateral():
    seq = {0:0,1:0,2:1,3:0}
    for n in range(4,145):
        seq[n]=2*seq[n-1]+seq[n-2]-2*seq[n-3]-seq[n-4]
    for n in range(-1,-100,-1):
        seq[n]=2*seq[n+3]+seq[n+2]-2*seq[n+1]-seq[n+4]
    fib = {0:0,1:1}
    for n in range(2,130):
        fib[n]=fib[n-1]+fib[n-2]
        fib[-n]=(-1)**(n+1)*fib[n]
    fib[-1]=1
    rows={0:seq}
    for i in range(1,33):
        r=rows[i-1]
        rows[i]={n:r[n+1]-r[n] for n in r if n+1 in r}
        r=rows[1-i]
        rows[-i]={n:-r[n+3]+r[n+2]+2*r[n+1] for n in r if n+3 in r}
    hits=[]
    for m in range(-32,33):
        for n in range(-32,33):
            t=n-m-3
            assert rows[m][n]*5 == (6+t)*fib[t] - (5*m+2*t)*fib[t+1]
            if not rows[m][n]:
                hits.append((m,n))
    assert hits==[(0,0),(0,1),(0,3),(0,5),(0,6),(1,0),(1,5)]
    print("A240847",hits)
    first = {0:1,1:5,2:19,3:61}
    for n in range(-1,-81,-1):
        first[n]=F(first[n+4]-5*first[n+3]+6*first[n+2]+4*first[n+1],8)
    assert [n for n in sorted(first) if not first[n]]==[-3,-2,-1]
    def a(n):
        return 2*(F(-2)**n*(9*n*n+6*n-1)+1)/27
    def b(n):
        return (F(-1)**n*(9*n*n+12*n+2)-F(2)**(n+1))/27
    for n in range(81):
        assert a(n)==sum(k*k*(-2)**k for k in range(n+1))
        assert b(n)==sum(k*k*(-1)**k*2**(n-k) for k in range(n+1))
    for n in range(-80,81):
        assert b(n)==-F(2)**n*a(-n-1)
        assert (a(n)==0)==(b(n)==0)==(n in (-1,0))
    print("A102841, A232601 and A232603 checked through negative index -80")

if __name__=="__main__":
    windows()
    bilateral()
