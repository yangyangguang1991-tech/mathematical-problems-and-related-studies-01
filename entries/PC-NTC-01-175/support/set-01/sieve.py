"""Exhaustive residue lift for prime and prime-square moduli. All pruning is exact.
Example: python -B sieve.py --jobs 3 11 13 19
"""
import sys,os,json,time,math,argparse,itertools,multiprocessing
from pathlib import Path
from functools import lru_cache
import numpy as np
from gmpy2 import mpz,jacobi
from hashlib import sha256
HERE=Path(__file__).resolve().parent
B=12
LEVELS=(1,2,4,12,24,72,144,720,1440)
U=[(1,0,0,0)] # form r
CAT={tuple(t[:3]):[tuple(y)for y in t[3]] for t in json.loads((HERE/'rules.json').read_text('utf8'))}
def rules(t):
    a=CAT.get(t,[])
    if len(a)<2 and U[0] not in a:a=U+a
    return a
BAR=[t for t in CAT if U[0] not in rules(t)]
def validate():
    assert __debug__ and len(BAR)==5
    for key in itertools.product(range(B),repeat=3):
        lst=rules(key)
        assert 1<=len(lst)<=2
        for a,b,c,k in lst:
            assert all(type(x)==int for x in (a,b,c,k))
            assert max(abs(a),abs(b),abs(c))<=3 and abs(k)<=24 and 2*a+b>=1
def divisible(t,p):
    r,m,l=t
    return any((a*r+b*m+c*l+k)%p==0 for a,b,c,k in rules((r%B,m%B,l%B)))
@lru_cache(None)
def divisors(d):
    L=set()
    for i in range(1,math.isqrt(d)+1):
        if d%i==0:L.update([i,d//i])
    return sorted(L)
@lru_cache(None)
def cyclo(d):
    a=(mpz(1)<<d)-1
    for k in divisors(d)[:-1]:
        a//=cyclo(k)
    return a
@lru_cache(None)
def factors(d):
    z=cyclo(d);out=[]
    if d<2:return []
    for k in range(1,min(22000,1700000//d)+1):
        u=k*d+1
        if u>z:break
        if u%2 and z%u==0:
            out.append(u)
            while z%u==0:z//=u
    if z>1:out.append(int(z))
    return out
def mods(n,prev):
    L={}
    for d in divisors(n):
        if prev%d==0:continue
        for u in factors(d):
            if u not in L:
                assert u>=3 and u%2 and n%d==0 and pow(2,d,u)==1
                L[u]=d
    return sorted((u,d)for u,d in L.items())
@lru_cache(maxsize=72)
def make_small(u,d):
    assert 3<=u<=1800000
    idx=np.arange(u//2+1,dtype=np.int64)
    sq=np.zeros(u,dtype=np.bool_)
    sq[idx*idx%u]=True
    q=np.empty(d,dtype=np.int64)
    q[0]=1
    for k in range(1,d):q[k]=int(q[k-1])*2%u
    return sq,q-1,(q-1)**2%u,4*q%u
def mask_small(A,u,d):
    sq,a,b,c=make_small(u,d)
    r,m,l=A
    return sq[(b[m%d]+a[r%d]*c[l%d])%u]
def mask_large(A,u,d):
    z=mpz(u)
    # One period, powers of 2. Full residues need not be reduced for Jacobi.
    a,b,c=A
    if d>1500 and len(a)<d//2:
        e=mpz(1)
        return np.fromiter((jacobi(((e<<(m%d))-1)**2+(((e<<(r%d))-1)<<((l%d)+2)),z)>=0 for r,m,l in zip(a.tolist(),b.tolist(),c.tolist())),np.bool_,count=len(a))
    t=[(mpz(1)<<i)-1 for i in range(d)]
    y=[x*x%z for x in t]
    w=[4*(x+1) for x in t]
    return np.fromiter((jacobi(y[m%d]+t[r%d]*w[l%d],z)>=0 for r,m,l in zip(a.tolist(),b.tolist(),c.tolist())),np.bool_,count=len(a))
def reduce_block(A,criteria):
    for u,d in criteria:
        if not A.shape[1]:break
        keep=(mask_small if u<=1800000 else mask_large)(A,u,d)
        A=A[:,keep]
    return A
def exceptions(A,p):
    # Narrow integers would be unsafe here. All rows are signed 64-bit.
    if A.shape[1]==0:return A
    assert A.dtype==np.int64
    keys=(A[0]%B)*144+(A[1]%B)*12+(A[2]%B)
    alpha=np.array([(rules(t)*2)[:2]for t in itertools.product(range(12),repeat=3)],np.int64)
    drop=np.zeros(A.shape[1],dtype=np.bool_)
    for i in range(2):
        v=alpha[keys,i].T
        drop|=((v[0]*A[0]+v[1]*A[1]+v[2]*A[2]+v[3])%p==0)
    return A[:,~drop]
def lifts(A,p,d,prev):
    n=d*p
    if d==1:
        ml=np.indices((p,p),dtype=np.int64).reshape(2,-1)
        for i in range(1,p,16):
            rs=np.arange(i,min(p,i+16),dtype=np.int64)
            yield np.vstack((np.repeat(rs,p*p),np.tile(ml,len(rs))))
        return
    for a,b,c in itertools.product(range(0,n,prev),repeat=3):
        if not A.shape[1]:break
        for i in range(0,A.shape[1],250000):
            yield A[:,i:i+250000]+np.array([[a],[b],[c]],dtype=np.int64)
    # r=0 (mod p) requires checking only the five classes lacking factor r.
    if d==12:
        assert math.gcd(12,p)==1
        ml=np.indices((p,p),dtype=np.int64).reshape(2,-1)
        for a,b,c in BAR:
            R=a*pow(p,-1,12)%12*p
            yield np.vstack((np.full(p*p,R,dtype=np.int64),b+12*ml[0],c+12*ml[1]))
def solve(p,verbose=False):
    assert type(p)==int and 5<p<1000 and math.gcd(p,12)==1
    assert p in (49,121,169,289) or all(p%i for i in range(2,math.isqrt(p)+1))
    validate()
    start=time.time()
    prev=1;A=None;record=[]
    for d in LEVELS+((1440*7,) if p in (7,49) else ()):
        n=p*d
        # For the injection at d=12 earlier filters may be skipped safely.
        criteria=mods(n,prev)
        pending=[]
        before=hit=0
        for X in lifts(A,p,d,prev):
            before+=X.shape[1]
            Y=reduce_block(X,criteria)
            hit+=Y.shape[1]
            if d==12:Y=exceptions(Y,p)
            if Y.shape[1]:pending.append(Y)
        A=np.hstack(pending)if pending else np.empty((3,0),dtype=np.int64)
        record.append([d,before,hit,A.shape[1],len(criteria),sha256(A.astype('<i8').tobytes()).hexdigest()])
        if verbose:print(p,record[-1][:5],round(time.time()-start,3),flush=True)
        prev=n
        if d>=12 and not A.shape[1]:break
    return dict(p=p,stages=record,unresolved=A.shape[1],sample=A[:,:8].T.tolist())
def task(p):
    start=time.time()
    r=solve(p)
    print('done',p,r['unresolved'],r['sample'][:2],round(time.time()-start,2),file=sys.stderr,flush=True)
    return r
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Do not disable assertions')
    pa=argparse.ArgumentParser()
    pa.add_argument('--jobs',type=int,default=1)
    pa.add_argument('p',type=int,nargs='+')
    args=pa.parse_args()
    if args.jobs>1:
        with multiprocessing.Pool(args.jobs)as pool:r=pool.map(task,args.p,chunksize=1)
    else:r=[task(p)for p in args.p]
    print(json.dumps(r,indent=1))
