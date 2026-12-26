"""Exact conjugate bounds, admissible triples, and repeated state vectors."""
from fractions import Fraction as F

def admissible(coef, Q, S):
    # X**d = sum(coef[j] * X**j).
    d = len(coef)
    def value(x):
        return x**d-sum(c*x**j for j,c in enumerate(coef))
    assert value(Q)<0
    if d==4:
        assert value(-S)>0>value(-F(3,4))
    else:
        assert S**(d-1)*Q >= 1
    a = k = 1
    while Q < (1+S**a)/(1-S**a):
        a += 1
    while Q**k < (1+S)/(1-S):
        k += 1
    rows = [[1]+[0]*(d-1)]
    for _ in range(a+k):
        old = rows[-1]
        rows.append([u+old[-1]*c for u,c in zip([0]+old,coef)])
    for row in rows:
        row[0] -= 1
    good = {}
    for i in range(1,a):
        x = rows[i]
        z = next(j for j in range(d) if x[j])
        for j in range(i+1,i+k):
            y = rows[j]
            if all(u*y[z]==v*x[z] for u,v in zip(x,y)):
                good[i,j] = F(y[z],x[z])
    print("bounds",a-1,k-1,"ratios",[(i,j,str(v)) for (i,j),v in good.items()])
    return good

def next_vector(V,blocks):
    W = {}
    for mask,v in V.items():
        for u in blocks:
            if mask&u:
                continue
            dest = (mask|u)>>1
            W[dest] = max(W.get(dest,-1),v+int(u!=0))
    return W

def check(coef,Q,S,E,x,y,shift,states,slope,exc):
    good = admissible(coef,Q,S)
    assert set(good) == set(E)
    blocks = [0]+[1+(1<<i)+(1<<j) for i,j in good]
    V = {0:0}
    B = []
    initial = None
    exceptions = {}
    for n in range(x+2*(y-x)+1):
        if n == x:
            initial = V
        if n == y:
            assert len(V)==states and V=={mask:c+shift for mask,c in initial.items()}
            print("equal state vectors up to translation",x,y,shift,states)
        nu = V[0]
        ans = (n-nu+1)//2
        if len(coef)==2:
            assert nu==n//4
        elif E==[(3,4)]:
            assert nu==2*(n//7)+int(n%7>=5)
        elif n>0 and ans!=1+(n+1)//3:
            exceptions[n] = ans
        B.append(ans)
        V = next_vector(V,blocks)
    assert exceptions==exc and F(y-x-shift,2*(y-x))==slope
    if E not in [[(2,3)],[(3,4)]]:
        assert 2*(y-x)%3==0 and y-x-shift==2*(y-x)//3
        assert not any(t>=x for t in exc)
    print("slope",slope,"exceptions",exceptions)

def main():
    check([1,1],F(8,5),F(5,8),[(2,3)],3,7,1,4,F(3,8),{})
    check([1,1,1],F(9,5),F(3,4),[(3,4)],4,11,2,7,F(5,14),{})
    check([1]*4,F(9,5),F(4,5),[(4,5)],14,17,1,11,F(1,3),{2:1,8:3})
    check([1,1,0],F(21,16),F(7,8),[(5,7),(13,14)],142,160,6,1655,
          F(1,3),{2:1,7:4,17:6,26:9,32:11})
if __name__ == "__main__":
    main()
