"""Short-prefix, Pell and arithmetic checks for the unconditional upper bounds."""
from pathlib import Path
import re
from fractions import Fraction as F

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    tex=(Path(__file__).resolve().parents[1]/"papers"/"support-02.tex").read_text("utf-8")
    sec=tex.split("Six further diagonals excluded at every height}")[1].split("Use $\\varepsilon=x+z")[0]
    data=re.findall(r"^\s*(\d+)&(\d+)&(\d+)",sec,re.M)
    assert len(data)==6
    for h,row in enumerate(data,1):
        a,x,z=map(int,row)
        assert a==1+(8<<(2*h)) and x*x-a*z*z==1 and z>=4
        assert 16<x and 2*x<2**123
        assert (2+(4<<h))**2<4*a
    print("Pell norms and height bounds",len(data))
    assert (1<<25)>365*7*4000
    c=F(25,10**7)
    assert F(197,10)*16*13**2*F(72,100)*(c*(F(3,2)+3*c)+F(1,400000))<F(1,4)
    assert (2*F(1419,1000)-F(1,128))**2>8+F(1,16384)
    assert F(1419,1000)**2/4+F(1,10000)<F(504,1000)<F(91**2,2**14)
    for m in range(17,257):
        err=F(86*(m+1)**2,1<<m)
        if m<=40:
            rest=F(m+11,128)
        elif m<=95:
            rest=max(F(4*(m+32),1024),F(64*(m+52),25*1024))
        else:
            rest=F(16*(m+m//8),1<<(m//8))
        assert err+rest<F(1,2)
        if m==256:assert err+rest<F(1,10000)
    print("Large-parameter endpoints passed")
    first={}
    for q in range(5,64,2):
        if not q&(q+1):continue
        counts=[0]*14
        for u in range(8192):
            x,y=u,u+1
            diff=0
            for i in range(1,14):
                a=x%2
                b=y%2
                diff+=a-b
                x=(q*x+1)//2 if a else x//2
                y=(q*y+1)//2 if b else y//2
                if x==y and not diff:
                    counts[i]+=1
                    break
        if any(counts):first[q]=counts
    assert sorted(first)==[5,9,17,21,51]
    print("First hits on a common denominator of 8192",first)
    for n in range(8,14):
        values=sorted([(q**2*sum(h[:n+1]),q) for q,h in first.items() if sum(h[:n+1])],reverse=True)
        order=[q for v,q in values]
        assert order==([21]if n<11 else [21,51,9,5]if n<13 else [21,51,9,17,5])
        assert len(set(v for v,q in values))==len(values)
        print(n,values)
if __name__=="__main__":
    main()
