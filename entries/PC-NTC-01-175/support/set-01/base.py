"""Direct small enumeration. No imports from the two residue checks."""
from math import isqrt
import json
def compute():
    count=family=0
    rest=[]
    for m in range(1,256):
        M=1<<m
        w=(M-1)**2
        for r in range(1,2*m):
            k=((1<<r)-1)*4
            for ell in range(1,2*m-r+1):
                count+=1
                s=w+(k<<ell)
                y=isqrt(s)
                if r==1 and ell==m:
                    assert y*y==s and y==M+1
                    family+=1
                elif y*y==s:
                    rest.append([m,r,ell,2*m-r-ell,y,(M-1+y)//2])
    assert count==11086720 and family==255
    assert rest==[[3,4,1,1,13,10],[3,4,2,0,17,12],[4,6,1,1,27,21],[5,8,2,0,71,51]]
    return dict(examined=count,diagonal=family,other_m_r_l_h_W_q=rest)
def trajectory(x,q=21):
    v=[x]
    for i in range(8):
        x=(q*x+1)//2 if x%2 else x//2
        v.append(x)
    return v
def example():
    a,b=map(trajectory,[176,177])
    assert a[-1]==b[-1]==305 and all(x!=y for x,y in zip(a[:-1],b[:-1]))
    assert all(sum(x%2 for x in u[:-1])==2 for u in (a,b))
    return [a,b]
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    print(json.dumps(dict(small=compute(),example=example()),indent=2))
