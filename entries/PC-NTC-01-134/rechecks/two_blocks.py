"""Small exact tests of the two-block construction and the earlier examples."""
from math import gcd
from itertools import product

def allowed(r,s,a,d,k):
    m=r+s
    S=max((r-1)*d,a+(s-1)*d)
    return k>m or (k>max(r,s) and (r,s)!=(k-1,k-1) and S-(m-k)*d>=k)

def cutoff(r,s,a,d):
    S=max((r-1)*d,a+(s-1)*d)
    m=r+s
    start=max(r,s)+1+int(r==s)
    if d==1:
        return start if S>=m else m+1
    return min(m+1,max(start,(m*d-S+d-2)//(d-1)))

def construction(r,s,a,d,k):
    E=list(range(0,(k-s)*d,d))+[a+j*d for j in range(k-r)]
    M=max(E)
    assert M>=k and gcd(*E)==1
    assert len(set(E))==2*k-r-s
    # At M=k the whole splitting field calculation reduces to
    # extracting the coefficient of X^(k-1) in the remainder modulo Q.
    if M!=k:
        return False
    # Matrix for multiplication by T modulo P, columns for (T^d)^i.
    def step(v):
        w=[0]+v[:-1]
        for j in E:
            if j<k:
                w[j]+=2*v[-1]
        return w
    v=[1]+[0]*(k-1)
    xs=[]
    for j in range(k):
        xs.append(v)
        for _ in range(d):
            v=step(v)
    # Compute the coordinates of T^a A(T^d)=B(T^d) in this basis.
    A=[(1 if a+j*d==k else -2) if j<k-r else 0 for j in range(k)]
    B=[(-1 if j*d==k else 2) if j<k-s else 0 for j in range(k)]
    def expand(coef):
        return [sum(c*t for c,t in zip(coef,row)) for row in zip(*xs)]
    v=expand(A)
    for _ in range(a):
        v=step(v)
    assert v==expand(B)
    # In this basis u_n is the last coordinate of A(T^d)*T^n.
    from fractions import Fraction
    mat=[[Fraction(t) for t in row]+[Fraction(i==k-1)] for i,row in enumerate(xs)]
    for j in range(k):
        i=next(i for i in range(j,k) if mat[i][j])
        mat[i],mat[j]=mat[j],mat[i]
        mat[j]=[t/mat[j][j] for t in mat[j]]
        for i in range(k):
            if i!=j and mat[i][j]:
                mat[i]=[u-mat[i][j]*t for u,t in zip(mat[i],mat[j])]
    ell=[row[-1] for row in mat]
    v=expand(A)
    seq=[]
    for i in range(max((r-1)*d,a+(s-1)*d)+k+1):
        seq.append(sum(c*t for c,t in zip(ell,v)))
        v=step(v)
    assert all(seq[j*d]==0 for j in range(r))
    assert all(seq[a+j*d]==0 for j in range(s))
    assert any(seq[:k])
    return True

def main():
    tests=full=0
    for r,s,a,d in product(range(1,7),range(1,7),range(1,15),range(1,8)):
        if gcd(a,d)>1 or (d==1 and a<r):
            continue
        m=r+s
        least=cutoff(r,s,a,d)
        for k in range(1,m+2):
            flag=allowed(r,s,a,d,k)
            assert flag==(k>=least)
            tests+=1
            if k<=m and flag:
                full+=construction(r,s,a,d,k)
    print("criteria, exact interpolation tests",tests,full)
    assert cutoff(3,3,1,3)==6 and cutoff(3,3,3,2)==5
    for k in range(4,31):
        u=[0]*(k-1)+[1]
        for i in range(k*k):
            u.append(u[i]+u[i+1])
        assert u[k:2*k-2]==[0]*(k-2)
        assert min(u[-k:])>0
        # Divide the numerator by X+2 from the leading term down.
        f=[(-2)**k,(-2)**(k-1)]+[0]*(k-1)+[1]
        q=[0]*(k+1)
        for j in range(k,-1,-1):
            q[j]=f[j+1]
            f[j]-=2*q[j]
        assert f[0]==0 and q[-1]==1
        v=[0]*(k-1)+[1]
        for i in range(2*k):
            v.append(-sum(t*x for t,x in zip(q[:-1],v[i:i+k])))
        assert v[k+1:k+3]==[0,0]
        if k==4:
            assert v[9]==-32
            print("order four",u[:13],v[:10])
    # Arithmetic bound used in setting a common step.
    for q in range(1,1000):
        phi=sum(gcd(q,j)==1 for j in range(1,q+1))
        assert 2*phi*phi>=q
    print("two earlier families through order 30 and totients through 999")

if __name__=="__main__":
    main()
