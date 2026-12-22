"""Independent recurrence for Euler up/down numbers at odd moduli."""
def euler(m,N):
    inv=pow(2,-1,m)
    E=[1]
    row=[1]
    for n in range(N):
        E.append((int(n==0)+sum(t*x*y for t,x,y in zip(row,E,reversed(E))))*inv%m)
        row=[1]+[(x+y)%m for x,y in zip(row,row[1:])]+[1]
    return E

E=euler(43**2,1810)
assert [n for n in range(1,43) if E[n]%43==0]==[12,13,27]
assert (E[12],E[54])==(1376,774)
a=[E[12+42*j]*(-1)**j for j in range(43)]
assert all(x%1849==43*((32+36*j)%43) for j,x in enumerate(a))
double=[r for r in range(3,1809) if E[r-1]%43==0 and E[r-2]==0]
assert double==[980]
print("Double drops in [3,1808]",double)
total=0
for p in (3,5,7,11,13,17,19,23,29,31,37,41,43):
    for j in range(1,10):
        m=p**j
        step=m-m//p
        if step>2500:
            break
        if j==2 and p==43:
            X=E
        else:
            X=euler(m,step+j+2)
        for n in range(1,min(len(X)-step,j+3)):
            assert (X[n]==0)==(X[n+step]==0)
            if n>=j:
                assert (X[n+step]-(-1)**(step//2)*X[n])%m==0
            total+=1
print("Short index and boundary comparisons",total)
