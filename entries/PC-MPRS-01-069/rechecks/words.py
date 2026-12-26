"""Exhaust the small factors and find all compatible shifts of the template."""
from collections import Counter

def digit(n):
    modulus=10
    while True:
        s=sum(pow(n+i,n,modulus) for i in range(3))%modulus
        if s:
            while s%10==0:
                s//=10
            return s%10
        modulus*=10

def complexity(L):
    if L<=3:
        return (1,9,40,66)[L]
    if L<=20:
        return 16*L+20
    if L<=100:
        return 12*L+100
    if L<=500:
        return 8*L+500
    a=500
    while a*10<=L:
        a*=10
    if L<=2*a:
        return 16*L-7*a
    if L<=3*a:
        return 9*L+7*a
    return 8*L+10*a

def main():
    period=bytes(digit(n) for n in range(1,4501))
    template=bytearray(period[:500])
    template[498]=0
    longest={}
    for s in range(1,500):
        run=best=0
        for j in range(1000):
            x,y=template[j%500],template[(j+s)%500]
            run=run+1 if x==0 or y==0 or x==y else 0
            best=max(best,run)
        longest[s]=best
    assert max(longest.values())==99
    winners=[s for s,r in longest.items() if r==99]
    assert winners==[100,200,300,400]
    print("compatibility histogram",sorted(Counter(longest.values()).items()))
    print("maximizing shifts",winners)
    for L in list(range(1,101))+[123,202,490,499,500]:
        word=period+period[:L-1]
        counts=Counter(word[i:i+L] for i in range(len(period)))
        assert len(counts)==complexity(L)
        assert (len(set(counts.values()))==1)==(L==500)
        if L<100:
            assert len(counts)%450
        if L<=4 or L in (19,20,21,99,100,499,500):
            print(L,len(counts),min(counts.values()),max(counts.values()))

if __name__=="__main__":
    main()
