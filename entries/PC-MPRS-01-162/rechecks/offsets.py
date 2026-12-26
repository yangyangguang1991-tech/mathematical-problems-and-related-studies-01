"""Small independent instances for the final-gap and probability statements."""
from math import comb

def replay(q,c,a):
    assert q*c==2**a-1
    x=1<<a
    y=x+c
    for t in range(a+1):
        assert (x%2,y%2)==(int(t==a),int(t==0))
        x=(q*x+1)//2 if x%2 else x//2
        y=(q*y+1)//2 if y%2 else y//2
    assert x==y==(q+1)//2

def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    tests=0
    for j in range(3,51):
        T=1<<j
        for q,c,a in [(T-1,T,2*j),(T+1,T-1,2*j),(T*T+T+1,T-1,3*j)]:
            if q*c!=2**a-1:
                assert q==T-1 and c==T and q*c==(1<<(2*j))-T
                # Shift the two single odd positions by j for an even offset.
                x=T*T
                y=x+c
                for t in range(2*j+1):
                    assert (x%2,y%2)==(int(t==2*j),int(t==j))
                    x=(q*x+1)//2 if x%2 else x//2
                    y=(q*y+1)//2 if y%2 else y//2
                assert x==y
            else:
                replay(q,c,a)
            tests+=1
        for g in [1,3,5,9]:
            m={1:1,3:2,5:4,9:6}[g]
            for factor,e in [(T-1,j),(T+1,2*j),(T*T+T+1,3*j),(2*T+1,2*j+2)]:
                assert pow(2,e*m*g,g*factor)==1
    print("Polynomial offset pairs",tests)
    print("Linear gap divisibility checks",48*4*4)
    count=0
    for j in range(9,99):
        T=1<<j
        for q,M in [(T+3,4),((T-1)**2,4),(T*T+T+3,5),(3*T+1,4)]:
            for r in range(1,j*j//(8*(2*M-1).bit_length())+1):
                assert pow(2,r,q)!=1
                count+=1
    print("Small proposed gaps excluded by direct modular evaluation",count)
    for n in range(1,129):
        assert 4**n*sum(comb(n,i) for i in range(n//8+1))<=4**(n//8)*5**n
    print("Binomial bounds",128)

if __name__=="__main__":
    main()
