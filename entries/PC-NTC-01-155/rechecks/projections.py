"""Exact tests for Sections 2B and 2C. Python 3.11+, no dependencies."""
from collections import Counter
from fractions import Fraction as Q
from onyx_depth import original_algorithm, reference_prefix, distance_table

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")

def block(z,b):
    x, pair, d = z,0,0
    for _ in range(b):
        assert x>2
        a,r = divmod(x,3)
        if not pair and r==1:
            x,pair,d=4*a+2,1,d+1
        else:
            pair=int(pair and r==0)
            x=2*a+int(r==2)
    return x,pair,d

def projected():
    base,_=reference_prefix(1000)
    h=distance_table(550000,base)
    cnt=0
    for z in range(20000,320000,37):
        for b in (1,2,5,9,13,17):
            x,pair,D=block(z,b)
            y=min([x-pair,x],key=lambda a:h[a])
            assert h[z]==b+D+h[y]
            assert abs(y*3**b-z*2**(b+D))<=15*3**b
            for d in range(D+1):
                new=y>>(D-d)
                assert new>=1 and h[z]>=b+d+h[new]
                assert abs(new*3**b-z*2**(b+d))<=16*3**b
                cnt+=1
    print("Projected block inequalities",cnt)

def progressions():
    count=0
    for k in range(1,21):
        for j in range(1,501):
            assert original_algorithm(9**k*j+1)[0]==3*k+original_algorithm(8**k*j+1)[0]
            count+=1
    print("Forced prefixes",count)
    # These finite cases test the Fourier implication, not the
    # asymptotic assertion about the absence of small denominators.
    passed=0
    for b in range(2,6):
        K=3**b
        J=8*K*K
        for B in (b,b+1,b+2,2*b):
            for L in range((3**B).bit_length(),(3**B).bit_length()+5):
                A,D=2**L,3**(B+b)
                rem=[m*A%D for m in range(1,K)]
                if min(min(r,D-r) for r in rem)*J<D*K:continue
                freq=Counter(((j*A+7)//3**B)%K for j in range(J,2*J))
                assert max(freq.values())*K<=10*J
                passed+=1
    assert passed
    print("Residue tests satisfying the finite spacing criterion",passed)

def log_interval(x):
    r=Q(x-1,x+1)
    # Bound the tail of the positive atanh series by a geometric sum.
    s=sum(2*r**(2*i+1)/(2*i+1) for i in range(52))
    return s,s+2*r**105/(105*(1-r*r))

def constant():
    a,b=log_interval(2)
    c,d=log_interval(3)
    # g = 11 / (9 log 3 - 11 log 2).
    lower=(3+33*a/(9*d-11*a))*a/(2*d)
    upper=(3+33*b/(9*c-11*b))*b/(2*c)
    assert Q(41351900765,10**10)<lower<upper<Q(41351900766,10**10)
    print("Certified interval for the lower-bound coefficient (4.1351900765, 4.1351900766)")

if __name__=="__main__":
    projected()
    progressions()
    constant()
