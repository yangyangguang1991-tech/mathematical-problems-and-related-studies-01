"""Full fourth-window replay plus a second enumeration and formal identities."""
from math import comb
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"support"/"set-02"))
import prefix

def formal(row,j,d):
    # At j=74 and d=31, the basis positions 0 and d are separated
    # enough for unambiguous decoding of all template offsets.
    coeff=Counter({(0,0):Q(1)})
    def power(t):
        choices=[(a,b,t-a*j-b*d) for a in range(6) for b in range(2)
                 if abs(t-a*j-b*d)<=3]
        assert len(choices)==1
        return choices[0]
    for x,y in row:
        more=Counter()
        for (a,b),c in coeff.items():
            more[a+1,b]+=c
            more[a,b]-=c
        for t,sign in [(x,-1),(y,1)]:
            a,b,r=power(t)
            more[a,b]+=sign*Q(2)**r
        coeff=more
    assert not any(coeff.values()),row

def independent(j):
    # Enumerate exponents directly. For a fixed smaller exponent,
    # either the exponents agree or the smaller one is v2(s).
    N=5*j-4
    H=1<<(N-j)
    q=(1<<j)-1
    nodes=[0]*6
    wins=[]
    last=[]
    def visit(s,u,v,path):
        m=len(path)
        nodes[m]+=1
        if s==0:
            wins.append(path)
            return
        if m==5:
            last.append((s,path))
            return
        d=(s&-s).bit_length()-1
        if min(u,v)>=d:
            return
        z=q*s
        if abs(z)<H:
            for e in range(max(u,v)+1,min(d,N-j)):
                visit(z,e,e,path+((e,e),))
        if d>=N-j:
            return
        for side in [-1,1]:
            if (v if side==-1 else u)>=d:
                continue
            t=z-side*(1<<d)
            # |t+side*2^e| < H, including strict endpoints.
            a=-side*t
            lo=max(d+1,1+(u if side==-1 else v),max(0,a-H).bit_length())
            hi=min(N-1,(a+H-1).bit_length()-1) if a+H>1 else -1
            for e in range(lo,hi+1):
                x,y=(e,d) if side==-1 else (d,e)
                r=t+side*(1<<e)
                assert abs(r)<H and r%(2<<d)==0
                visit(r,x,y,path+((x,y),))
    visit(1,-1,-1,())
    assert sorted(wins)==sorted(prefix.templates(j))
    assert nodes==[1,583,79061,6337442,2052700,1]
    T=1<<j
    assert last==[(-21*T**3+33*T**2,((0,3),(1,j),(3,j+1),(4*j,j+2),(4*j+2,j+4)))]
    print("Independent visits",*nodes)
    print("Independent solutions by number of odd steps",sorted(Counter(map(len,wins)).items()))

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    j=74
    fixed=prefix.templates(j)[:17]
    d=31
    fixed.extend([((0,1),(d,d),(j,2*j+1),(4*j,3*j)),
                  ((j+d,0),(2*j,j),(2*j+d+1,j+d),(3*j+d,4*j+d))])
    for row in fixed:
        formal(row,j,d)
    print("Formal identities",len(fixed),flush=True)
    count=visits=0
    for j in range(16,75):
        result=prefix.check(j)
        count+=len(result["hits"])
        visits+=sum(result["visits"])
        if j==16 or j%10==0 or j==74:
            print(j,result["visits"],len(result["hits"]),flush=True)
    print("Full replay for 16 through 74",count,visits,flush=True)
    independent(74)
if __name__=="__main__":
    main()
