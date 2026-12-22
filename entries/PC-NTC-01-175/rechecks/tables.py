"""Cross-check both printed tables, the numerical cutoffs and the recorded lift schedule."""
from pathlib import Path
import re,json
from math import prod,isqrt,lcm
from fractions import Fraction as F

ROOT=Path(__file__).resolve().parents[1]
P=ROOT/"support"/"set-01"
def load(name):
    return json.loads((P/name).read_text("utf-8"))
def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    lines=(ROOT/"papers"/"manuscript.tex").read_text("utf-8").split("Appendix. The exact linear forms and residue classes}")[-1]
    forms={int(i):tuple(map(int,row)) for i,*row in re.findall(r"(\d+)&\((-?\d+),(-?\d+),(-?\d+),(-?\d+)\)",lines)}
    assert set(forms)==set(range(1,24)) and len(set(forms.values()))==23
    assert forms[1]==(1,0,0,0)
    keys=re.findall(r"\((\d+),(\d+),(\d+)\)&(\d+),(\d+)",lines)
    rules=load("rules.json")
    assert len(keys)==len(rules)==103
    checked={}
    for r,m,l,x,y in keys:
        key=tuple(map(int,(r,m,l)))
        assert key not in checked and max(key)<12
        checked[key]=[forms[int(x)],forms[int(y)]]
        for a,b,c,k in checked[key]:
            if (a,b,c,k)==forms[1]:continue
            assert (a*key[0]+b*key[1]+c*key[2]+k)%12==0
    for r,m,l,ab in rules:
        f=list(map(tuple,ab))
        if len(f)==1:f=[forms[1]]+f
        assert f==checked.pop((r,m,l))
    assert not checked
    for a,b,c,k in forms.values():
        z=2*a+b
        assert a>=0 and c<=a and 1<=z<=5
        assert 32*(8*z-2*a+c)+min(k,0)>0
        assert 256*(5-z)+a-c-k>=0
        # Even region: 2m+2 <= r+l < 4m-4, 2l <= m-2.
        assert 7>=4*a+b and (7-4*a-b)*10>=k-4*a+c-a
        assert 2*z+c-a>=0 and 10*(2*z+c-a)+4*a-2*(c-a)+2*k>=2
    print("Forms",len(forms),"listed keys",len(keys),"unlisted",12**3-len(keys))
    P0=[p for p in range(11,140) if all(p%d for d in range(2,isqrt(p)+1))]
    assert prod(P0)==47688793574281857464329681579285428844601593586668729
    assert 12*prod(P0)>49*10**52
    cert=load("certificate.json")
    allrows=cert["sieves"]
    targets=sorted([p for p in range(7,158) if all(p%i for i in range(2,isqrt(p)+1))]
                   +[163,173,179,181,193,197,199,223,233,239,251,269,271,283,293,397]
                   +[49,121,169,289])
    assert len(targets)==54 and targets==[row["p"] for row in allrows]
    assert all(not row["unresolved"] and row["stages"][-1][3]==0 for row in allrows)
    P1=lcm(*targets)
    assert P1==int(cert["P"]) and 900*P1>9*10**104
    assert isqrt(900*P1)==int(cert["N"])==30557766542996967618154818664478653581382100245638392
    assert 5131034105==int(cert["items"])==sum(s[1] for r in allrows for s in r["stages"])
    assert all(s[0]*r["p"]<1440000 for r in allrows for s in r["stages"])
    assert [r["p"] for r in allrows if r["stages"][-1][0]==10080]==[7,49]
    assert allrows[0]["stages"][-1][1]==4116
    print("Full schedule",len(targets),P1,isqrt(900*P1),cert["items"])
    rows=[row for row in allrows if row["p"] in P0]
    assert [row["p"]for row in rows]==P0
    assert all(not row["unresolved"] and row["stages"][-1][3]==0 for row in rows)
    assert [row["p"]for row in rows if row["stages"][-1][0]==1440]==[113]
    assert all(row["stages"][-1][0]==720 for row in rows if row["p"]!=113)
    stages=[s for row in rows for s in row["stages"]]
    assert len(stages)==241 and sum(s[1] for s in stages)==757040385
    print("Sieve schedule",len(P0),prod(P0),len(stages),sum(s[1] for s in stages))
    print("Stage counts at 11",[s[:4]for s in rows[0]["stages"]])
    # For r+l=2a+1 and a>m, l<=a and r>=a+1. Only
    # m=l or a constant slice can annul an allowed form.
    fixes=[]
    for r,m,l,x,y in keys:
        r,m,l,x,y=map(int,(r,m,l,x,y))
        if (r+l)%2==0:continue
        for j in [x,y]:
            assert j in (1,3,4,5,7,8,9,11,13,16,17,18,19,20,21)
            if j in (4,13,17,18):
                assert m==-forms[j][-1]
                fixes.append((r,m,l))
    assert sorted(fixes)==[(4,1,1),(4,3,1),(6,2,3),(6,4,1),(11,2,2)]
    print("Constant slices",sorted(fixes))
    hits=[]
    for m in range(4,10):
        for b in range(3,m):
            for l in range(1,m-1):
                v=(1<<(2*m+2*b-2))+((1<<m)-1)**2-(4<<l)
                if isqrt(v)**2==v:hits.append((m,b,l))
    assert not hits
    print("Short even range",hits)
    c=F(46,10**7)
    assert F(197,10)*16*14**2*(c+2*c*c+F(1,500000))<F(408,1000)
    c=F(18,10**7)
    assert F(197,10)*16*13**2*F(72,100)*(c*(F(3,2)+3*c)+F(1,400000))<F(1,5)
    assert 16*10**18<2**64
    assert 200004*64<10**13//400000-7 and 200010*64<10**13//200000-9
    print("Rational cutoffs passed")
    # Unit construction in Part IV. Trial division and the contribution
    # of factors above the trial bound do not assume squarefreeness.
    primes=[p for p in range(3,10000,2) if all(p%i for i in range(2,isqrt(p)+1))]
    for h in range(1,47):
        A=1+(8<<(2*h))
        B=isqrt(4*A)+2
        assert [p for p in primes if A%(p*p)==0]==([3] if h%3==0 else [11] if h==26 else [])
        assert A<2**96<10000**10 and F(10001,10000)**4<F(1001,1000)
        bound=F(566,100)*(1<<max(45,h))
        assert B<=bound<2**49
        S=F(1001,1000)*(F(3,2) if h<=45 else 1)
        assert 50+F(289,100)*bound*(1+F(694,1000)*49)*S<404*10**14
    y=999*10**23
    assert 404*10**14 < F(41,10**11)*y
    c=F(164,10**7)
    assert 39500*F(41,10**11)+F(1,y)<c
    assert F(197,10)*16*121*F(7,10)*(c*(F(701,1000)+3*c)+F(1,79000))<F(646,1000)
    assert F(694,2000)*(F(2001,1000)+F(6,y))<F(701,1000)
    print("Bounds for all 46 positive gaps passed")
    special={0:[(3,5,9)],1:[(2,4,5),(3,3,13),(4,3,27)],2:[(3,4,17),(5,4,71)],
             5:[(1,3,11)],7:[(2,5,45)],11:[(2,4,181)],13:[(1,3,181)]}
    count=0
    for d in range(111):
        for m in range(1,49):
            pairs={(2*m+d,(1<<m)-1)}
            if d%2==0 and m==1:
                pairs.add((0,2<<(d//2)))
                if d:pairs.add((d//2+2,(2<<(d//2))-1))
            if d==3:pairs.add((m+2,(3<<m)-1))
            pairs.update((k,w) for mm,k,w in special.get(d,[]) if mm==m)
            rhs=((1+(1<<d))<<(2*m))-(2<<m)+1
            hits=set()
            for k in range(rhs.bit_length()):
                w=isqrt(rhs-(1<<k))
                if w>0 and w*w==rhs-(1<<k):hits.add((k,w))
            assert hits==pairs,(m,d,hits,pairs)
            count+=len(hits)
    print("Positive solutions with m from 1 to 48 and d from 0 to 110",count)
if __name__=="__main__":
    main()
