"""Exact binary rank tests for the factorial last-nonzero-digit word."""
from itertools import combinations
from math import factorial

def det(rows):
    a=[sum(int(b)<<j for j,b in enumerate(row)) for row in rows]
    for j in range(len(a)):
        i=next((i for i in range(j,len(a)) if (a[i]>>j)&1),None)
        if i is None:
            return 0
        a[i],a[j]=a[j],a[i]
        for i in range(j+1,len(a)):
            if (a[i]>>j)&1:
                a[i]^=a[j]
    return 1

def direct(v,n):
    def h(m):
        return [v[i:i+n] for i in range(m)]
    return (det(h(n))
           +2*det([row+[1] for row in h(n)]+[[1]*n+[0]])
           +4*det([row+[1] for row in h(n+1)]))

def small(b,which,s):
    # Ordinary, complemented, or with an extra row and a column of ones.
    extra=int(which==2)
    result=0
    indices=range(5)
    # For each set of deleted local rows the local columns are forced.
    for count in range(extra,6):
        for rows in combinations(indices,count):
            cols=[]
            term=1
            for i in indices:
                x=int(i<b+extra)
                y=int(4-i<b)
                r=int(i in rows)
                c=y-x+r
                if c not in (0,1):
                    term=0
                    break
                if c:
                    cols.append(i)
                bit=(2 if x!=y else r)+3*min(x,y)
                term&=(s>>bit)&1
            if term:
                assert len(rows)==len(cols)+extra
                matrix=[[[1,0,1,1,0][(i-j)%5]^int(which==1) for j in cols]+[1]*extra
                        for i in rows]
                result^=det(matrix)
    return result

def step(b,s):
    d,c,r=(small(b,i,s) for i in range(3))
    return d+2*(d^c)+4*r

def transition(s,b):
    nxt=step(b+1,s) if b<4 else step(0,s>>3)
    return step(b,s)+8*nxt

def main():
    a,b=0,1
    hits=[]
    for n in range(1,15001):
        a,b=b,(a+b)%100000
        if a%10000==0:
            hits.append(n)
        if n==7500:
            assert (a,b)==(90000,45001)
    assert hits==[7500,15000] and (a%10000,b%10000)==(0,1)
    print('Fibonacci indices divisible by 10000 in one period',hits)
    t=[0]
    for n in range(1,626):
        u,r=divmod(n,5)
        t.append((t[u]+u+[0,0,1,0,2][r])%4)
        x=factorial(n)
        while x%10==0:
            x//=10
        assert n==1 or x%10==[6,2,4,8][t[-1]]
    v=[(y-x)%2 for x,y in zip(t,t[1:])]
    for i,x in enumerate(v):
        assert x==([0,1,1,0][i%5] if i%5<4 else 1-v[i//5])
    seed=direct(v,0)+8*direct(v,1)
    assert seed==53
    states=[seed]
    table={}
    for s in states:
        assert (s&1) or (s&8)
        table[s]=[transition(s,b) for b in range(5)]
        for nxt in table[s]:
            if nxt not in states:
                states.append(nxt)
    assert sorted(states)==[46,47,53,55,61,62]
    for s in sorted(states):
        print(s,*table[s])
    def at(n):
        return seed if n==0 else table[at(n//5)][n%5]
    for n in range(101):
        assert at(n)==direct(v,n)+8*direct(v,n+1)
    # Check the degree count for a sample admissible set of parameters.
    for k in range(2,24):
        for h in range(k*k+k,k*k+k+200):
            d=h+4+(2*h)//(k+1)
            assert (d-h-3)*(k+1)>2*h
    print('The table is closed. Direct elimination agrees for state indices 0 through 100.')

if __name__=='__main__':
    main()
