"""Directed decimal bounds for the constant exp(gamma) in the mean-value theorem."""
def up(n,d):
    assert d>0
    return -((-n)//d)

def tangent(m):
    # P_0(X)=X, P_{r+1}=(1+X^2)P'_r. P_r(tan z)=d^r/dz^r tan z.
    p=[0,1]
    for r in range(1,2*m):
        d=[i*p[i] for i in range(1,len(p))]
        p=[u+v for u,v in zip(d+[0,0],[0,0]+d)]
        if r%2:
            yield p[0]

def enclose(n=20000,m=520,N=1450,places=2100,guard=20):
    S=10**(places+guard)
    # Scale all real endpoints by S. Do not round to nearest.
    lo=sum(S//j for j in range(1,n+1))-up(S,2*n)
    hi=sum(up(S,j) for j in range(1,n+1))-S//(2*n)
    for j,t in enumerate(tangent(m),1):
        q=4**j
        v=q*(q-1)*n**(2*j)
        u=(-1)**(j-1)*t*S
        lo+=u//v
        hi+=up(u,v)
    assert j==m
    rad=up(abs(u),v)
    lo-=rad
    hi+=rad
    assert 0<lo<=hi<11*S
    # Bound exp(gamma + log n) by positive Taylor terms.
    ll=hh=ol=oh=S
    for i in range(1,N+1):
        ll=ll*lo//(S*i)
        hh=up(hh*hi,S*i)
        ol+=ll
        oh+=hh
    # First omitted term / (1-hi/(S*(N+2))).
    oh+=up(hh*hi*(N+2),(N+1)*(S*(N+2)-hi))
    low=ol//(n*10**guard)
    high=up(oh,n*10**guard)
    assert high==low+1
    assert low//10**(places-45)==1781072417990197985236504103107179549169645214
    return low,high,10**places
