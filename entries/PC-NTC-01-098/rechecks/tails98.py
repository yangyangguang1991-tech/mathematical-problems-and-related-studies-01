"""Certify the tails and the entire finite complement of seven specified indices."""
from fractions import Fraction as F
from pathlib import Path
import re

def check():
    text=(Path(__file__).resolve().parent.parent/'papers'/'manuscript.tex').read_text(encoding='utf-8')
    # The last decimal can end directly at a newline.
    decimals=list(map(F,re.findall(r'(?m)^(-?\d+\.\d{40})(?:\\{2})?\s*$',text)))
    assert len(decimals)==7
    radius=F(1,10**19)
    coefficients=[(-21,-21)]+[(c-radius,c+radius) for c in decimals[:3]]
    bases=[(b-radius,b+radius) for b in decimals[3:]]
    assert all(0<l<u<1 for l,u in bases)
    assert all(v[0]>w[1] for v,w in zip(bases,bases[1:]))
    norms=[max(map(abs,pair)) for pair in coefficients]
    high=sum(c*b[1]**200 for c,b in zip(norms,bases))
    low=sum(c*(bases[-1][1]/b[0])**200 for c,b in zip(norms[:3],bases[:3]))+bases[-1][1]**200
    assert high<1 and low<coefficients[-1][0]
    possible=[]
    for n in range(-199,200):
        lower=upper=1 if n%2 else -1
        for cr,br in zip(coefficients,bases):
            powers=[v**n for v in br]
            ends=[c*v for c in cr for v in powers]
            lower+=min(ends)
            upper+=max(ends)
        if lower<=0<=upper:possible.append(n)
    assert possible==[0,3,5,16,20,51,61]
    print("Only positions not excluded on the entire box",possible)
    print("Other positions excluded in [-199,199]",399-len(possible))
    print("Both tails excluded from absolute index 200.")
if __name__=='__main__':
    check()
