"""Integer grids for admissible interval families. All inequalities use rationals."""
from fractions import Fraction as F
from math import prod

def extend(U,d,a,b):
    # U[L] is the largest right sum attainable with left sum L.
    V=list(U)
    for L in range(a,d):
        if V[L-a]>=0:
            V[L]=max(V[L],V[L-a]+b)
            if V[L]>d:
                return
    return V

def families(d):
    def recur(xs,U):
        if xs:
            yield xs
        for a in range(xs[-1][1] if xs else 1,d):
            for b in range(a+1,d+1):
                V=extend(U,d,a,b)
                if V is None:
                    break
                yield from recur(xs+((a,b),),V)
    yield from recur((),[0]+[-1]*(d-1))

def trial(d):
    count=tight=logtight=0
    for xs in families(d):
        count+=1
        n=len(xs)
        B=F(xs[-1][1],d)
        a0=F(xs[0][0],d)
        s=[F(b-a,a) for a,b in xs]
        spacings=[F(b-(xs[i-1][1] if i else 0),d) for i,(a,b) in enumerate(xs)]
        expM=prod(1+r for r in s)
        assert sum(s)<=B
        assert expM<=prod(1+h for h in spacings)<=(1+B/n)**n
        assert all((b-a)<=xs[0][0] for a,b in xs)
        assert all(r*r<=2*a0 for r in s)
        m=d//xs[0][1]
        model=n<=m and all(a*(m+1)==d*i and b*m==d*i for i,(a,b) in enumerate(xs,1))
        assert (sum(s)==B)==model
        assert (expM==(1+B/n)**n)==model
        tight+=int(model)
        assert (expM==prod(1+h for h in spacings))==model
        logtight+=int(expM==prod(1+h for h in spacings))
    return count,tight,logtight

def cutoff_test():
    for m in range(1,51):
        eps=F(1,4*(m+1))
        model=[(F(j,m+1),F(j,m))for j in range(1,m+1)]
        xs=model[:-1]+[(model[-1][0],1-eps)]
        Q=sum((b-a)/a for a,b in xs)
        assert xs[-1][1]-Q==eps/m and sum(b-a for a,b in xs)==F(1,2)-eps
        for A in range(1,m+2):
            for B in range(1,A+1):
                # Endpoint difference plus the difference in measures
                lower=abs(1-eps-F(B,A))+abs(F(1,2)-eps-F(B*(B+1),2*A*(A+1)))
                assert lower>=2*eps
    print("Shortened last interval verified through m = 50")

def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    data=[trial(d) for d in range(2,19)]
    print("Denominator, families, equality in Q, equality in the spacing bound")
    for d,row in enumerate(data,2):
        print(d,*row)
    print("Totals across denominators",*map(sum,zip(*data)))
    cutoff_test()
    for d in range(1,61):
        for i in range(1,d+1):
            t=F(i,d)
            p=d//i
            assert max((j+1)*min(t,F(1,j)) for j in range(1,2*d+2))==max((p+1)*t,F(p+2,p+1))
    print('One-interval formula through denominator 60')

if __name__=="__main__":
    main()
