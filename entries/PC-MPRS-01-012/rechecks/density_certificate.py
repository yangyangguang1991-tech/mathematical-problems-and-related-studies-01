"""Certified bounds for density(c(n)<1). NumPy is used solely for int64 arithmetic."""

import argparse
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import numpy as np

if not __debug__:
    raise SystemExit("Enable assertions.")


def primes(limit):
    ok = bytearray(b"\x01")*(limit+1)
    ok[:2] = b"\0\0"
    for p in range(2, isqrt(limit)+1):
        if ok[p]:
            ok[p*p::p] = b"\0"*((limit-p*p)//p+1)
    return [p for p in range(3, limit+1, 4) if ok[p]]


def log_bracket(x):
    if x < 1:
        a,b = log_bracket(1/x)
        return -b,-a
    z=(x-1)/(x+1)
    if z == 0:
        return F(0),F(0)
    z2=z*z
    power=z
    total=F(0)
    for j in range(14):
        total += 2*power/(2*j+1)
        power *= z2
    return total, total+2*power/(29*(1-z2))


LOG2 = log_bracket(F(2))


def binary_log_bin(x, scale):
    n,d = x.numerator, x.denominator
    if n&(n-1)==0 and d&(d-1)==0:
        t=scale*(n.bit_length()-d.bit_length())
        return t,t
    if x<1:
        lo,hi=binary_log_bin(1/x,scale)
        return -hi,-lo
    if x>=2:
        j=n.bit_length()-d.bit_length()
        if n < d<<j:
            j-=1
        lo,hi=binary_log_bin(x/(1<<j),scale)
        return lo+j*scale,hi+j*scale
    l,u=log_bracket(x)
    l=scale*l/LOG2[1]
    u=scale*u/LOG2[0]
    return l.numerator//l.denominator, -((-u.numerator)//u.denominator)


def factors(p):
    yield F(1)
    if p==2:
        k=1
        while True:
            tr = 1 if k<=2 else 2 if k<=4 else ((1<<(k-4))+(-1)**(k-1))//3+3
            yield F(tr,1 if k<=3 else 1<<(k-3))
            k+=1
    else:
        c=F(p+1,p-1)
        yield c
        power=p
        k=2
        while True:
            c-=F(4 if k%2==0 else 2,power)
            yield c
            power*=p
            k+=1


def add_shift(out, source, step):
    if abs(step)>=len(out):
        return
    if step==0:
        out+=source
    elif step>0:
        out[step:] += source[:-step]
    else:
        out[:step] += source[-step:]


def joint_start(ps,scale,unit,bound):
    fine=1<<30
    offset=scale*bound
    start=[np.zeros(2*offset+1,dtype=np.int64) for _ in range(2)]
    choices=[]
    for p in ps:
        row=[]
        weight=unit
        for r in factors(p):
            if weight==0:
                break
            u,v=binary_log_bin(r,fine*scale)
            row.append((r,u,v))
            weight//=p
        choices.append(row)

    def visit(idx,weight,lo,hi,prod):
        if idx==len(ps):
            l=lo//fine
            u=ceildiv(hi,fine)
            if u-l>1:
                l,u=binary_log_bin(prod,scale)
            for i,z in enumerate((l,u)):
                if -offset<=z<=offset:
                    start[i][offset+z]+=weight
            return
        p=ps[idx]
        for r,dx,dy in choices[idx]:
            tail=weight//p
            stop=weight-ceildiv(weight,p)
            if stop:
                visit(idx+1,stop,lo+dx,hi+dy,prod*r)
            if tail==0:
                break
            weight=tail

    visit(0,unit,0,0,F(1))
    return start


def simulate(ps,scale,unit,bound):
    offset=scale*bound
    start=np.zeros(2*offset+1,dtype=np.int64)
    head=[2]+[p for p in (3,7,11,19) if p in ps]
    masses=joint_start(head,scale,unit,bound)
    for p in ps:
        if p in head:
            continue
        out=[np.zeros_like(start),np.zeros_like(start)]
        active=masses
        for factor in factors(p):
            shifts=binary_log_bin(factor,scale)
            children=[]
            for i,cur in enumerate(active):
                carry=cur//p
                # The integer counts sent to the stopping branch bound
                # floor(cur*(p-1)/p) from below, within one count per bin.
                stop=np.maximum(cur-carry-1,0)
                add_shift(out[i],stop,shifts[i])
                children.append(carry)
            if not any(np.any(x) for x in children):
                break
            active=children
        masses=out
    return masses,offset


def ceildiv(x,y):
    return -((-x)//y)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--prime-cutoff",type=int,default=50000)
    parser.add_argument("--scale",type=int,default=32768)
    parser.add_argument("--half-width",type=int,default=6)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    P=args.prime_cutoff
    if P < 19 or P >= 5000000 or args.half_width < 1 or args.scale < 1:
        raise ValueError("Use 19 <= cutoff < 5000000 and a positive scale and half-width.")
    S=args.scale
    unit=1<<58
    ps=primes(P)
    (lower_pos,upper_pos),center=simulate(ps,S,unit,args.half_width)
    # Outward-round each term of the short prime sums to a rational.
    # The remaining sums over all integers are <= 1/R by telescoping.
    R=5000000
    precision=10**24
    tail_primes=[p for p in primes(R) if p>P]
    tail_square=F(sum(ceildiv(precision,p*p) for p in tail_primes),precision)+F(1,R)
    eta=P*(F(sum(ceildiv(precision,p*(p-1)) for p in tail_primes),precision)+F(1,R))
    assert eta<1
    eta_exp=eta/(1-eta)
    low=F(0)
    # For score <= -k*(3/P), P(Y >= -score) <= (exp(eta)-1)/(2^k-1).
    # Test bins within 99 tail scales individually. All remaining bins have
    # a uniform exponentially small loss. For bins within one tail scale
    # ordinary first-moment Markov is also available.
    end=min(center,ceildiv(3*99*S,P))
    for z in range(1,end):
        x=F(z*P,3*S)
        k=x.__floor__()
        loss=min(F(1),eta/x)
        if k:
            loss=min(loss,eta_exp/(2**k-1))
        low+=F(int(upper_pos[center-z]),unit)*(1-loss)
    count=int(upper_pos[:center-end+1].sum())
    last_k=(end*P)//(3*S)
    if last_k:
        low+=F(count,unit)*max(F(0),1-eta_exp/(2**min(99,last_k)-1))
    # Strict positivity of the unseen positive increments a.s. is not
    # needed here: a finite lower-rounded score >=0 suffices in absence
    # of unseen squares. Dropped mass always counts against certification.
    good=int(lower_pos[center:].sum())
    upper=1-F(good,unit)
    # A single unseen negative log2 increment has size at most 4/P.
    # For a nonnegative score s, at least floor(s*P/4)+1 square events
    # are necessary for strict negativity. A third-order bound suffices.
    for k,factorial in ((1,1),(2,2),(3,6)):
        lo=center+ceildiv(4*(k-1)*S,P)
        hi=len(lower_pos) if k==3 else center+ceildiv(4*k*S,P)
        count=int(lower_pos[lo:hi].sum())
        upper+=F(count,unit)*tail_square**k/factorial
    assert 0<=low<=upper<=1
    digits=10**8
    result={
        "prime_cutoff":P,"number_of_active_odd_primes":len(ps),"log2_mesh":f"1/{S}",
        "histogram_range":[-args.half_width,args.half_width],"probability_unit":unit,
        "retained_counts_lower_rounded":int(lower_pos.sum()),
        "retained_counts_upper_rounded":int(upper_pos.sum()),
        "strictly_negative_lower_rounded":int(lower_pos[:center].sum()),
        "strictly_negative_upper_rounded":int(upper_pos[:center].sum()),
        "joint_prefix":[2,3,7,11,19],
        "lower_bound_exact":str(low),"upper_bound_exact":str(upper),
        "certified_outward_decimal":[(low*digits).__floor__()/digits,(upper*digits).__ceil__()/digits],
        "upper_square_tail":str(tail_square),"positive_tail_eta":str(eta),
        "tail_completion_prime_limit":R,"tail_mgf":"E 2^(Y/(3/P)) <= exp(eta)",
        "sum_zero_on_grid_lower":int(lower_pos[center]),"sum_zero_on_grid_upper":int(upper_pos[center]),
    }
    data=json.dumps(result,indent=2)+"\n"
    if args.out:
        args.out.write_text(data,encoding="utf8")
    print(data,end="")


if __name__=="__main__":
    main()
