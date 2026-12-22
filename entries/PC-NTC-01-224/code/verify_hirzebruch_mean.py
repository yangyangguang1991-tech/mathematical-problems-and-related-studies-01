"""Exact finite transcription checks for the mean theorem; diagnostics are not proofs."""
from pathlib import Path
from fractions import Fraction
from math import isqrt, factorial, log, fsum
import json,hashlib

def primes_upto(n):
    a=bytearray(b'\x01')*(n+1)
    a[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if a[p]:a[p*p:n+1:p]=b'\x00'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if a[p]]

def S(n,d):
    q=n//d
    return q*(n+1)-d*q*(q+1)//2

def E(n,p):
    ans=S(n,p-1)
    power=p
    while power<=n:
        ans-=S(n,power)
        power*=p
    return ans

def vp_fact(n,p):
    ans=0
    while n:
        n//=p;ans+=n
    return ans

def digit_sum(n,p):
    ans=0
    while n:
        n,r=divmod(n,p);ans+=r
    return ans

def main():
    floor_checks=0
    for n in range(1,121):
        for d in range(1,152):
            direct=sum(j//d for j in range(1,n+1))
            f=Fraction(n%d,d)
            expanded=Fraction(n*n,2*d)-Fraction(n,2)+Fraction(n,d)+Fraction(d,2)*f*(1-f)-f
            assert S(n,d)==direct==expanded,(n,d)
            floor_checks+=1
    exponent_checks=0
    product_checks=0
    for n in range(1,101):
        ps=primes_upto(n+1)
        for p in ps:
            from_digits=sum(digit_sum(j,p)//(p-1) for j in range(1,n+1))
            from_legendre=sum(j//(p-1)-vp_fact(j,p) for j in range(1,n+1))
            assert E(n,p)==from_digits==from_legendre>=0,(n,p)
            exponent_checks+=1
        if n<=30:
            left=1
            for j in range(1,n+1):
                hj=1
                for p in primes_upto(j+1):hj*=p**(j//(p-1))
                assert hj%factorial(j)==0
                left*=hj//factorial(j)
            right=1
            for p in ps:right*=p**E(n,p)
            assert left==right,n
            product_checks+=1
    diagnostics=[]
    for n in [100,1000,10000,100000,1000000]:
        ps=primes_upto(n+1)
        coefficients=[E(n,p) for p in ps]
        assert min(coefficients)>=0
        value=fsum(e*log(p) for e,p in zip(coefficients,ps))
        diagnostics.append({'N':n,'sum_D_over_N_to_3_over_2':value/n**1.5,
                            'coefficient_method':'exact integer E_p, followed by floating-point weighted logarithms',
                            'status':'finite convergence diagnostic only'})
    result={'floor_sum_checks':floor_checks,'independent_exponent_checks':exponent_checks,
            'direct_integer_product_checks':product_checks,'all_exact_checks_passed':True,
            'diagnostics':diagnostics,
            'limits':'The computation checks identities at finite arguments. The asymptotic estimate requires the proof in the paper.'}
    path=Path(__file__).with_name('hirzebruch_mean_exact_checks.json')
    path.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
