"""Conjugate tests in Q(sqrt(85)) and the finite covering formula."""
from fractions import Fraction as Q

def mul(x,y):
    a,b = x
    c,d = y
    return a*c+85*b*d,a*d+b*c

def power(x,j):
    val = (Q(1),Q(0))
    for _ in range(j):
        val = mul(val,x)
    return val

def plus(x,y):
    return x[0]+y[0],x[1]+y[1]

def neg(x):
    return -x[0],-x[1]

def ge(x):
    a,b = x
    if b>0:
        return a>=0 or 85*b*b>a*a
    if b<0:
        return a>0 and a*a>85*b*b
    return a>=0

def crossing():
    y = -Q(1,8),Q(1,8)
    z = Q(1,8),Q(1,8)
    one = (Q(1),Q(0))
    assert plus(power(z,3),neg(power(y,3)))==one
    for a,expected in [(1,17),(3,9),(5,7)]:
        for b in range(a+2,20,2):
            x = mul(plus(power(z,b),one),plus(power(y,a),neg(one)))
            u = mul(plus(power(z,a),one),plus(power(y,b),neg(one)))
            if ge(plus(x,neg(u))):
                assert b==expected and (x==u)==(a==3)
                print("odd crossing",a,b,"equal",x==u)
                break
        else:
            raise AssertionError(a)

def prefixes(g,j):
    a,b = g*j,3*g
    # Greedy is exact in each residue, since the forbidden start differences are 1, 2 and 3.
    nu = [0]*(24*g+1)
    for n in range(1,len(nu)):
        nu[n] = nu[n-1]
        if n>b:
            # Direct per-residue enumeration, independent of the prefix formula.
            val = 0
            for i in range(g):
                sites = len(range(i,n,g))
                occupied = set()
                for start in range(sites-3):
                    trial = {start,start+j,start+3}
                    if not trial&occupied:
                        occupied.update(trial)
                        val += 1
            nu[n] = val
        k,r = divmod(n,4*g)
        assert nu[n]==g*k+max(0,r-3*g)
    cnt = [(n-x+1)//2 for n,x in enumerate(nu)]
    word = [v-u for u,v in zip(cnt,cnt[1:])]
    p = 4*g if g%2==0 else 8*g
    assert word[p:]==word[:-p]
    assert all(word[d:]!=word[:-d] for d in range(1,p))
    return p,sum(word[:p])

if __name__=="__main__":
    crossing()
    for g in range(1,17):
        assert prefixes(g,1)==prefixes(g,2)
        print("scale",g,"period and increment",prefixes(g,1))
