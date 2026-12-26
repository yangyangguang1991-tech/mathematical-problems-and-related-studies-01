"""Finite Newton interpolation for periodic exponent data."""
from math import comb,lcm
def module(p,a,k):
    q=a*k
    lam=(p-1)*p**(q-1) if p!=2 else (1 if q==1 else 2 if q==2 else 2**(q-2))
    L=lcm(a,lam)
    M=L
    while M%p==0:
        M//=p
    return p**q,L,M

def test(p,a,k,t,special):
    Q,L,M=module(p,a,k)
    P=p**t
    z=L//M
    s=0
    while z>1:
        s+=1
        z//=p
    j=2 if special else 1+p
    table=[0]*P
    table[j]=a-1 if special else 1
    dif=table[:]
    coeff=[]
    for _ in range(P*s):
        coeff.append(dif[0])
        dif=[(x-y)%(L//M) for x,y in zip(dif[1:]+dif[:1],dif)]
    assert not any(dif)
    word=[]
    for n in range(1,2*P+1):
        E=M*sum(d*comb(n,i) for i,d in enumerate(coeff[:n+1]))+L
        assert E%L==M*table[n%P]%L and E>0
        u=n
        v=0
        while u%p==0:
            u//=p
            v+=1
        word.append(pow(p,v*E%a,Q)*pow(u,E,Q)%Q)
    assert word[:P]==word[P:]
    assert [i+1 for i,d in enumerate(word[:P]) if d!=1]==[j]
    assert all(word[i]!=word[i+P//p] for i in [j-1] if i+P//p<len(word))
    return len(coeff)
cases=[(2,a,1,2,True) for a in (4,8,16,32,64)]
cases+=[(2,1,q,q+1,False) for q in range(2,7)]
cases+=[(3,1,q,q+1,False) for q in (2,3,4)]
cases+=[(5,1,2,3,False),(3,2,1,4,False)]
lengths=[test(*args) for args in cases]
print("New period constructions",len(cases))
print("Largest difference table depth",max(lengths))
# For binomial basis elements of degree d, test the common period from
# the degree bound after imposing P(0)=0 and the factor M.
count=0
for p,a,k in [(2,2,2),(2,4,1),(3,1,2),(3,2,1),(5,1,2)]:
    Q,L,M=module(p,a,k)
    for d in range(1,17):
        step=1
        while step*p<=d:
            step*=p
        def block(n):
            e=M*comb(n,d)+L
            v=0
            while n%p==0:
                n//=p
                v+=1
            return pow(p,e*v%a,Q)*pow(n,e,Q)%Q
        for n in range(1,Q*step+1):
            assert block(n)==block(n+Q*step)
            count+=1
print("Shifts of binomial exponents",count)
