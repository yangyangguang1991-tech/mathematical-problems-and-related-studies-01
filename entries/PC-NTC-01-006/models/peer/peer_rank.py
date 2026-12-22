"""Certify multiplicative independence of both parameters at maximizing orbits.

The verifying step uses fractions and Rouche disks. Numerical complex roots only
propose rational disk centers; `verify` rechecks each saved certificate exactly.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from pathlib import Path
import argparse
import json

HERE=Path(__file__).resolve().parent


def add(z,w):return z[0]+w[0],z[1]+w[1]
def times(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def norm1(z):return abs(z[0])+abs(z[1])


def shift(p,center):
    c=list(map(Q,p));powers=[(Q(1),Q(0))]
    for _ in range(len(c)):powers.append(times(powers[-1],center))
    out=[]
    for j in range(len(c)):
        a=(Q(0),Q(0))
        for k in range(j,len(c)):
            x,y=powers[k-j];w=c[k]*comb(k,j);a=add(a,(w*x,w*y))
        out.append(a)
    return out


def abssq_interval(p,c,r):
    b=shift(p,c);err=sum(norm1(z)*r**i for i,z in enumerate(b) if i)
    return tuple(sum((max(0,abs(x)-err) if lower else abs(x)+err)**2 for x in b[0]) for lower in (True,False))


def intervals(row,c,r):
    b=shift(row['field'],c)
    nonlinear=norm1(b[0])+sum(norm1(z)*r**i for i,z in enumerate(b) if i>=2)
    assert nonlinear<max(abs(b[1][0]),abs(b[1][1]))*r
    return abssq_interval(row['X'],c,r),abssq_interval(row['Y'],c,r)


def signpair(x,y,a,b):
    def power(z,p):return (z[0]**p,z[1]**p) if p>=0 else (z[1]**p,z[0]**p)
    def side(z):return 1 if z[0]>1 else -1 if z[1]<1 else 0
    u,v=power(x,a),power(y,b);return side(x)*side((u[0]*v[0],u[1]*v[1]))


def verify(row):
    c,d=[tuple(map(Q,z)) for z in row['centers']];r=Q(row['radius']);a,b=row['powers']
    assert (c[0]-d[0])**2+(c[1]-d[1])**2>(2*r)**2
    A=intervals(row,c,r);B=intervals(row,d,r)
    assert signpair(*A,a,b)*signpair(*B,a,b)==-1


def make(row):
    import sys
    sys.path.insert(0,str(HERE/'peer_flint'))
    from flint import acb_poly,fmpq
    roots=acb_poly([fmpq(t) for t in row['field']]).roots(1e-13)
    centers=[tuple(Q(round(float(u)*100000),100000) for u in (z.real,z.imag)) for z in roots]
    r=Q(1,10000);boxes=[intervals(row,c,r) for c in centers]
    for norm in range(1,25):
        for b in range(1,norm+1):
            for a in {norm-b,b-norm}:
                signs=[signpair(*box,a,b) for box in boxes]
                for i,j in combinations(range(len(boxes)),2):
                    if signs[i]*signs[j]!=-1:continue
                    out={k:row[k] for k in ('first','h','field','X','Y')}
                    out.update(centers=[[str(u) for u in centers[k]] for k in (i,j)],radius=str(r),powers=[a,b]);verify(out);return out
    raise ArithmeticError('no certificate in search rectangle')


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');arg=ap.parse_args();dest=HERE/'peer_rank.json'
    if arg.check:
        cert=json.loads(dest.read_bytes())
        for datum in cert:
            for row in datum['maximizers']:verify(row)
    else:
        cert=[]
        for p in sorted(HERE.glob('peer_strong_*.json')):
            data=json.loads(p.read_bytes());rows=data['positive_above_bound'];best=max(r['sums']-r['differences'] for r in rows)
            winners=[make(r) for r in rows if r['sums']-r['differences']==best]
            cert.append(dict(group=data['group'],max_gap=best,maximizers=winners))
        dest.write_text(json.dumps(cert,indent=2)+'\n')
    print([(d['group'],len(d['maximizers']),[r['powers'] for r in d['maximizers']]) for d in cert])
