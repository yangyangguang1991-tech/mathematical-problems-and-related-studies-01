"""Check the four-ratio table by exact inclusion-exclusion."""
from fractions import Fraction as F
from math import gcd, lcm, prod

def admissible_density(divisors):
    # Ordinary density of odd integers divisible by none of these odd integers.
    ds=sorted(set(divisors));ds=[d for i,d in enumerate(ds) if all(d%v for v in ds[:i])]
    coeff={1:1}
    for d in ds:
        for t,c in list(coeff.items()):
            v=lcm(t,d);coeff[v]=coeff.get(v,0)-c
    return sum(F(c,2*t) for t,c in coeff.items()),tuple(ds)


def term(i,e,ratios):
    a,b=ratios[i];lo=F(1,4*b*b);hi=F(1,e*a*a)
    if hi<=lo:return F(0),[]
    cuts={lo,hi};denials=[]
    for j,(A,B) in enumerate(ratios[:i+1]):
        for t in (b*b,a*b,a*a):
            for T in (B*B,A*B,A*A):
                if j==i:continue
                start=max(lo,F(T,4*B*B*t));stop=min(hi,F(T,e*A*A*t))
                if start>=stop:continue
                cuts.update((start,stop));denials.append((start,stop,T//gcd(T,t)))
    cuts=sorted(cuts);rows=[];amount=F(0)
    for x,y in zip(cuts,cuts[1:]):
        prob,ds=admissible_density(d for l,r,d in denials if l<=x<r)
        amount+=(y-x)*prob
        if rows and rows[-1][2]==ds:rows[-1]=(rows[-1][0],y,ds)
        else:rows.append((x,y,ds))
    return amount,rows



ORDERS=([(13,11),(7,5),(9,7),(5,3)],[(13,11),(9,7),(7,5)])
P=(3,5,7,11,13)


def smooth(d):
    for p in P:
        while d%p==0:d//=p
    return d==1


def check_extra():
    # For an odd rough core, test every possible status change on [675,900).
    cuts={675,900};candidates=[]
    for a,b in ORDERS[0]:
        rows=[]
        for d in range(1,899//(a*a)+1,2):
            if not smooth(d):continue
            x=d*b*b;y=d*a*b;z=d*a*a;lo=max(675,z);hi=min(900,4*x)
            if lo<hi:rows.append((x,y,z,lo,hi));cuts.update((lo,hi))
        candidates.append(rows)
    counts=[];cuts=sorted(cuts)
    for lo,hi in zip(cuts,cuts[1:]):
        blockers=set();used=set();gain=0
        for rr in candidates:
            raw=set()
            for x,y,z,l,h in rr:
                if l<=lo<h:
                    v={x,y,z};raw.update(v)
                    if not v&blockers:gain+=1;used.update(v)
            blockers.update(raw)
        assert not {243,405,675}&used
        counts.append((lo,hi,gain))
    return counts


def main():
    base=F(0);out=[]
    for e,ratios in enumerate(ORDERS,1):
        for i,r in enumerate(ratios):
            contribution,rows=term(i,e,ratios);base+=contribution
            out.append(dict(e=e,ratio=r,contribution=str(contribution),segments=[[str(x),str(y),ds] for x,y,ds in rows]))
    assert base==F(4718531351,331411830750)
    density=prod(F(p-1,p) for p in (2,*P));more=density*(F(1,675)-F(1,900));assert more==F(16,225225)
    extra=check_extra();upper=F(3,8)-(base+more)/2;assert upper*F(2718282,10**6)<1
    assert upper == F(487633596383,1325647323000) and upper*F(271853,100000)<1
    assert sum(len(row["segments"]) for row in out) == 12
    for row in out:
        for lo,hi,ds in row["segments"]:
            print(row["e"], *row["ratio"], lo, hi, ds)
    print(base,more,len(extra),upper)


if __name__ == '__main__':
    main()
