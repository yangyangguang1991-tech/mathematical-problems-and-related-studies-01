"""Equality cases, including the two fixed-multiplier minima."""
from collections import Counter

def replay(q,z,pairs):
    k = len(pairs)
    n = z+k
    mod = 1 << n
    X = -sum((1<<(i+a))*pow(q,-i-1,mod) for i,(a,b) in enumerate(pairs))%mod
    x,y = X,X+1
    left,right = [],[]
    for i in range(n):
        if x%2:
            left.append(i-len(left))
            x = q*x+1
        if y%2:
            right.append(i-len(right))
            y = q*y+1
        x //= 2
        y //= 2
        assert (x == y and len(left) == len(right)) == (i == n-1)
    assert list(zip(left,right)) == pairs and len(left)==len(right)==k
    return X,x

def reduced(q,z):
    def visit(a,b,r,path,loops,seen):
        key = a,b,r
        assert key not in seen
        path = [(a,b)]+path
        if (q-2)*r == (1<<a)-(1<<b):
            loops = loops+1
        if r == 1:
            replay(q,z,path)
            yield path,loops
        for i in range(a+1):
            for j in range(b+1):
                value,rem = divmod(2*r+(1<<i)-(1<<j),q)
                if not rem and (i,j,value)!=key:
                    yield from visit(i,j,value,path,loops,seen|{key})
    for i in range(z):
        for a,b in ((i,z),(z,i)):
            r,rem = divmod((1<<a)-(1<<b),q)
            if not rem:
                yield from visit(a,b,r,[],0,set())

def exact(q,z,k):
    # Direct enumeration of ordered exponents, retaining loops up to depth k.
    def visit(a,b,r,path):
        for i in range(a+1):
            for j in range(b+1):
                if not path and (max(i,j)!=z or i==j):
                    continue
                v,rem = divmod(2*r+(1<<i)-(1<<j),q)
                if rem:
                    continue
                word = [(i,j)]+path
                if len(word)<k:
                    yield from visit(i,j,v,word)
                elif v==1:
                    yield replay(q,z,word)
    return list(visit(z,z,0,[]))

def three(q):
    # Current value of the higher-grade arm is q^h times the other plus D.
    def search(h,D,k):
        if (h,D)==(0,0):
            return int(k==3)
        assert D != 0 and (not h or D%q)
        total = 0
        for j in range(2):
            i = (j+D)%2
            g = h+i-j
            if k+max(j,h+i)>3:
                continue
            v = ((q**i*D+i-q**g*j)//2 if g>=0 else (1-q*D)//2)
            total += search(abs(g),v if g else abs(v),k+j+min(0,g))
        return total
    return search(0,1,0)

def main():
    for q,k,t,n,x,y in [[7,3,1,8,148,200],[21,3,1,12,784,1775],[9,4,1,11,1804,5783],[17,4,1,13,5624,57350],[9,5,2,13,700,5054],[9,6,3,15,19324,313421],[9,7,4,17,104060,3797312],[5,7,4,15,20772,49528],[5,8,4,16,8308,49528],[5,9,4,17,108180,1612028]]:
        z = 2*(q.bit_length()-1)+t
        assert k+z == n and exact(q,z,k) == [(x,y)]
        print(q,k,z,n,x,y)
    for q,low,top in [(5,4,8),(9,6,13)]:
        for z in range(low,top+1):
            rows = list(reduced(q,z))
            print(q,z,sorted(Counter((len(path),loops) for path,loops in rows).items()))
            for path,loops in rows:
                if loops:
                    print("loop",path)
        count = three(q)
        assert count == (q==9)
        print(q,"three odd steps:",count)
    for j in range(33):
        path = [(3,0)]*j+[(6,0),(7,0),(7,0),(7,13)]
        replay(9,13,path)
        path = [(2,0)]*j+[(3,0),(3,0),(3,1),(3,1),(4,8)]
        replay(5,8,path)
    print("Both families replayed for 0 through 32 initial repetitions.")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
