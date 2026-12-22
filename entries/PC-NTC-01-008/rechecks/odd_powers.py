"""Independent valuation test at the first two finite checkpoints."""
from math import isqrt
if not __debug__:
    raise SystemExit("Use ordinary Python without -O.")
n=1<<25
# The product of primes with odd exponent is the squarefree kernel.
# Update it at all odd powers, canceling the preceding factor at even powers.
# The interval ends at n, so even very large prime factors are handled.
def layer(N):
    from array import array
    kernel=array("I",[1])*(N+1)
    prime=bytearray([1])*(N+1)
    prime[0]=prime[1]=0
    for p in range(2,isqrt(N)+1):
        if prime[p]:
            prime[p*p::p]=bytes((N-p*p)//p+1)
    for p in range(2,N+1):
        if not prime[p]:
            continue
        power=p
        add=True
        while power<=N:
            if add:
                for i in range(power,N+1,power):
                    kernel[i]*=p
            else:
                for i in range(power,N+1,power):
                    kernel[i]//=p
            power*=p
            add=not add
    count=total=0
    prev=False
    for i in range(2,N+1):
        k=kernel[i]
        good=prime[k] and k!=i
        if good and prev:
            count+=1
            total+=10**17//(i-1)+10**17//i
        prev=good
        if i==1000001:
            print("Through one million",count,total)
            assert count==5095
    print("Below",N,"pairs",count,"scaled sum",total)
    assert (count,total)==(85965,49381629142806260)
layer(n)
