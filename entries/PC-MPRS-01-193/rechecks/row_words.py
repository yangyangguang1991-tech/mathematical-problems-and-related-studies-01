"""Exact arithmetic checks for jump locations and sharp gap bounds in fixed-trace rows."""
from collections import Counter
from math import gcd,isqrt
import json


def positive_divisors(v):
    for d in range(1,isqrt(v)+1):
        if v % d==0:
            yield d
            if d*d!=v:
                yield v//d


def jump_counts(n):
    """Each ordered pair of inverse residues produces its own endpoint."""
    drops=Counter()
    for r in range(1,n):
        for h in range(1,n-r+1):
            g=gcd(r*h-1,n-r-h)
            assert g>0
            for c in positive_divisors(g):
                if c>=max(r,h):
                    drops[(n-r-h)//c]+=1
    return drops


def word_rows(limit):
    """Enumerate L/R words by their first switch and both possible next letters."""
    stack=[]
    for a in range(1,limit-1):
        stack.extend(((1,1,a,a+1),(a+1,a,1,1)))
    counts=Counter()
    while stack:
        a,b,c,d=stack.pop()
        n=a+d
        counts[n,(a+b)//(c+d)]+=1
        if n+b<=limit:
            stack.append((a+b,b,c+d,d))
        if n+c<=limit:
            stack.append((a,a+b,c,c+d))
    return counts


def modulus_progression(parity,bound):
    primes=[p for p in range(3,bound+1,2) if all(p%d for d in range(2,isqrt(p)+1))]
    if parity=="even":
        value,mod,q=0,4,2
    elif parity=="odd":
        value,mod,q=5,18,3
        primes.remove(3)
    else:
        assert parity=="odd_small"
        value,mod,q=1,2,None
    constraints=[]
    for p in primes:
        a=next(x for x in range(p) if pow((x*x-4)%p,(p-1)//2,p)==p-1)
        value+=mod*((a-value)*pow(mod,-1,p)%p)
        mod*=p
        constraints.append([p,a])
    n=value+mod*max(0,(6*bound+20-value)//mod+1)
    allowed={}
    for c in range(1,bound+1):
        roots=[]
        for r in range(1,c+1):
            if gcd(c,r)!=1:
                continue
            h=1 if c==1 else pow(r,-1,c)
            if (n-r-h)%c==0:
                roots.append([r,h])
        if roots:
            allowed[c]=roots
    expected={1:[[1,1]]}
    if q is not None:
        expected[q]=[[1,1]]
    assert allowed==expected and n%2==(0 if parity=="even" else 1)
    return {"case":parity,"excluded_moduli_up_to":bound,"residue":str(value),"progression_modulus":str(mod),
            "test_trace":str(n),"small_admissible_moduli":sorted(allowed),"prime_residues":constraints}


def run():
    limit=300
    words=word_rows(limit)
    maxima={"even":[0,0],"odd":[0,0]}
    waits={}
    for n in range(3,limit+1):
        jumps=jump_counts(n)
        direct={m:words[n,m]-words[n,m+1] for m in range(n-1)}
        assert all(d>=0 for d in direct.values())
        assert jumps==Counter({m:d for m,d in direct.items() if d})
        internal=sorted(m for m in jumps if m<n-2)
        assert max(jumps)==n-2 and jumps[n-2]==1
        q=2 if n%2==0 else 3
        gaps=[b-a for a,b in zip(internal,internal[1:])]
        waits[n]=max(gaps,default=0)
        assert all(b-a<=(n-2)//q-a for a,b in zip(internal,internal[1:]))
        if n>=6 and n%2==0:
            assert waits[n]>=(n-2)//2-(n-2)//3
        if gaps:
            key="even" if n%2==0 else "odd"
            if max(gaps)>maxima[key][1]:
                maxima[key]=[n,max(gaps)]
    for t in range(1,(limit-2)//6+1):
        n=6*t+2
        assert waits[n]==t
        assert words[n,2*t]==3 and words[n,3*t+1]==1
        assert all(words[n,m]==2 for m in range(2*t+1,3*t+1))
    return {"independent_LR_words_all_traces_through":limit,"total_words":sum(words.values()),
            "row_differences_compared":sum(n-1 for n in range(3,limit+1)),
            "all_jump_multiplicities_match_direct_word_differences":True,
            "largest_raw_wait_observed_with_its_trace":maxima,"explicit_n_equals_6t_plus_2_through_t":(limit-2)//6,
            "CRT_progressions":[modulus_progression(p,b) for b in (5,11,23,47,97)
                                for p in ("even","odd","odd_small")]}


if __name__=="__main__":
    print(json.dumps(run(),indent=2))


