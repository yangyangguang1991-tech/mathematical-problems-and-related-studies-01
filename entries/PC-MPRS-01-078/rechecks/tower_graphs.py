"""Enumerate the entire functional graph of x -> (b-1)^x modulo b^m."""
from array import array
from collections import Counter

def require(ok, note):
    if not ok:
        raise ArithmeticError(note)

def graph(b,m):
    n = b**m
    a = b-1
    image = array("I")
    y = 1
    for x in range(n):
        image.append(y)
        y = y*a % n
    require(y==1,(b,m,"period"))
    fixed = [x for x,r in enumerate(image) if x==r]
    require(len(fixed)==1,(b,m,fixed))
    t = 1
    for _ in range(m):
        t = image[t]
    require(t==fixed[0], (b,m,"tower"))
    depth = Counter()
    for start in range(n):
        y = start
        for j in range(m+2):
            if y==t:
                break
            y=image[y]
        else:
            raise ArithmeticError((b,m,"long orbit",start))
        require(j==m+1 if start%2==0 else j<=m,(b,m,start,j))
        depth[j]+=1
    require(depth[m+1]==n//2,(b,m,depth))
    v = (b & -b).bit_length() - 1
    u = ((b-2) & -(b-2)).bit_length() - 1
    for j in range(m+1):
        period = 2**max(1,m*v-j*(u+v-1)) * (b >> v)**(m-j)
        require(sum(depth[k] for k in range(j+1)) == n//period,(b,m,"histogram",j))
    return n,depth

if __name__=="__main__":
    samples = [(b,m) for b in range(4,102,2) for m in range(1,10) if b**m<=200000]
    total=0
    for b,m in samples:
        n,depth=graph(b,m)
        total+=n
        if (b,m) in {(4,8),(6,5),(12,4),(100,2)}:
            print("base",b,"precision",m,"depth histogram",sorted(depth.items()))
    print(len(samples),"graphs,",total,"inputs, one fixed point in every graph")
