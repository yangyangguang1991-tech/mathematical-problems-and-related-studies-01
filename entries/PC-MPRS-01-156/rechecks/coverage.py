"""Exact checks of the short tables, the examples and the interval argument."""
from itertools import product
from math import gcd

def small():
    for L in (4,5):
        for m in range(2,2*L-2):
            if gcd(m,L)>1:
                continue
            count=largest=0
            for q in product(range(L),repeat=L-2):
                r=[0,(-m)%L]+[(-m*i)%L+L*b for i,b in enumerate(q,2)]
                bad=[h for h in range(L) if len({
                    (r[(m*i+h)%L]-m*r[i])%(L*L)
                    for i in range(1,L) if (m*i+h)%L})==1]
                count+=1
                largest=max(largest,len(bad))
            assert count==L**(L-2)
            assert largest==(0 if (L,m) in ((4,3),(5,4)) else 1)
            print(L,m,count,largest)

from itertools import combinations

def differences(Z):
    return {x-y for x in Z for y in Z}

def trajectory(x,L,m,r,n):
    v=[x]
    tot=0
    for _ in range(n):
        i=x%L
        tot+=bool(i)
        x,z=divmod((m if i else 1)*x+r[i],L)
        assert not z
        v.append(x)
    return v,tot

def witnesses():
    for L in range(5,30):
        for H in [2*L+2,3*L+2,10*L+2]:
            Z={1,H,1-H}|{-H-i for i in range(L-4)}
            assert len(Z)==L-1 and {i%L for i in Z}==set(range(1,L))
            assert differences(Z|{0})==differences(Z)
            W=differences(Z)
            assert all(any(i*t not in W for i in range(1,L)) for t in W if t>0)
    r=[0,8,1,169,92]
    assert trajectory(1821,5,2,r,5)==([1821,730,146,60,12,5],3)
    assert trajectory(1822,5,2,r,5)==([1822,729,310,62,25,5],3)
    P={77+7*a for a in [-1,*range(1,10)]}-{91}
    assert {7*i for i in range(1,11)}<=differences(P)
    assert {(-x*pow(4,-1,11))%11 for x in P}==set(range(11))-{0,2}
    assert (-102*pow(4,-1,11))%11==2
    print("Tile and short examples passed")
    L,m,k,s=5,12,3,2
    N=L**k
    M=m**s
    r=[0,8,1,4,2]
    assert all((m*i+c)%L==0 for i,c in enumerate(r))
    constants={}
    for w in product(range(L),repeat=k):
        if sum(map(bool,w))!=s:continue
        a=0
        for j,i in enumerate(w):
            a=a*(m if i else 1)+r[i]*L**j
        assert a not in constants
        constants[a]=w
        start=(-a*pow(M,-1,N))%N
        path,q=trajectory(start,L,m,r,k)
        assert tuple(x%L for x in path[:-1])==w and q==s and N*path[-1]==M*start+a
    Z=set(constants)
    P=set(r[1:])
    assert Z=={a*x+b*y for x,y in product(P,repeat=2)
              for a,b in [(12,5),(12,25),(60,25)]}
    assert len(Z)==48 and set(range(1,N))<=differences(Z)
    assert not (differences(Z)-{0})&{t*N for t in range(-20,21)}
    print("Expanding block",L,m,N,M,len(Z),"covered",N-1)
    # For offsets 1 through 32, seek 5^q times a positive mergeable
    # offset in a grid interval. Reconstruct all word choices backwards.
    dct={a-b:(constants[b],constants[a]) for a,b in product(Z,repeat=2)}
    ex=next(i for i in range(1,m+1) if pow(L,i,m)==1)
    target=(L**ex-1)//m
    assert r[2]==1 and ex==2 and target==2
    depths=[]
    for start in range(1,33):
        ranges=[(start,start)]
        for j in range(2000):
            low,high=ranges[-1]
            v=target
            q=0
            while v<low:v*=L;q+=1
            if v<=high:break
            ranges.append((M*low//N,(M*high+N-1)//N))
        else:raise AssertionError("Search budget")
        words=[((0,)*q+(0,0,2),(0,)*q+(2,0,0))]
        for low,high in reversed(ranges[:-1]):
            z=max(low,(N*v-(N-1)+M-1)//M)
            assert z<=high and abs(N*v-M*z)<N
            words.append(dct[N*v-M*z])
            v=z
        assert v==start
        A,B=[sum((w[t] for w in reversed(words)),()) for t in range(2)]
        p=0
        a=0
        for k,i in enumerate(A):
            p+=bool(i)
            a=a*(m if i else 1)+r[i]*L**k
        x=(-a*pow(m**p,-1,L**len(A)))%L**len(A)
        obs=[]
        for z,w in [(x,A),(x+start,B)]:
            path,t=trajectory(z,L,m,r,len(A))
            assert tuple(u%L for u in path[:-1])==w
            obs.append((path[-1],t))
        assert obs[0]==obs[1]
        depths.append(len(A))
    print("Replayed 32 complete witness pairs",min(depths),max(depths))
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions.")
    small()
    witnesses()
