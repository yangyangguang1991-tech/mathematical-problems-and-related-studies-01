"""Construct and replay certificates without using the short-case structure proof."""
from math import gcd
from collections import deque,Counter
from hashlib import sha256
import json
def find(L,m,r,c):
    def F(y):
        u=y%L
        return (m*y+r[u])//L if u else y//L
    todo=deque([((0,c),())])
    seen={(0,c)}
    while todo:
        (s,D),pre=todo.popleft()
        if len(pre)>=7:continue
        for j in range(L):
            y=m**s*j+D
            t=s+int(y%L!=0)-int(j!=0)
            z=(t,F(y)-m**t*F(j)) if t>=0 else (-t,F(j)-m**(-t)*F(y))
            if z==(0,0):
                word=pre+(j,)
                # Reconstruct one ordinary integer. Ties retain ordering.
                x=a=i=k=0
                b=c
                for h,digit in enumerate(word):
                    v=(digit-a)*pow(m,-i,L)%L
                    x+=v*L**h
                    a+=m**i*v
                    b+=m**k*v
                    assert a%L==digit
                    i+=int(a%L!=0)
                    k+=int(b%L!=0)
                    a,b=F(a),F(b)
                    if i>k:a,b,i,k=b,a,k,i
                def run(u):
                    count=0
                    for _ in word:
                        count+=int(u%L!=0)
                        u=F(u)
                    return u,count
                assert run(x)==run(x+c) and 0<=x<L**len(word)
                return x,len(word)
            if z not in seen:
                seen.add(z);todo.append((z,pre+(j,)))
    raise AssertionError((L,m,r,c))
def main():
    groups=[]
    digest=sha256()
    for a in [2,3]:
        for L in range(3,2*a*a+1):
            m=L+a
            if gcd(L,m)>1 or m**(L-1)>=L**L:continue
            stats=Counter()
            for mask in range(1<<(L-1)):
                r=[0]+[(-m*j)%L-L*((mask>>(j-1))&1) for j in range(1,L)]
                assert all(m*j+r[j]>1 for j in range(1,L))
                d=gcd((L-1)*r[1],*(t-r[1] for t in r[2:]))
                while gcd(d,L*m)>1:d//=gcd(d,L*m)
                cutoff=max(map(abs,r))*(L+1)//(L**2-m)
                for c in range(d,cutoff+1,d):
                    x,n=find(L,m,r,c);stats[n]+=1
                    digest.update(f'{L},{m},{mask},{c},{x},{n}\n'.encode())
            groups.append(dict(L=L,m=m,tables=1<<(L-1),checks=sum(stats.values()),lengths=dict(stats)))
    total=sum(g['checks'] for g in groups)
    assert len(groups)==7 and total==103755
    entries={(0,0)}
    for pos in range(4):
        entries={(q+int(j!=0),(5 if j else 1)*u+4**pos*j) for q,u in entries for j in (0,2,3,5)}
    E={u for q,u in entries if q==3}
    diff={x-y for x in E for y in E}
    assert len(E)==108 and set(range(-255,256))<=diff
    return dict(checks=total,groups=groups,certificate_sha256=digest.hexdigest(),
                tile=dict(constants=len(E),smallest=min(E),largest=max(E),differences=len(diff)))
if __name__=='__main__':print(json.dumps(main(),indent=1))
