"""Exact verification of the finite steps for the word-complexity theorem.
Python standard library only. Prints a JSON receipt. The recurrence proof is in the main paper.
"""
from collections import Counter
from functools import cache
from itertools import product
from hashlib import sha256
import json

B=(6,9,6,7,8,9,4,7,0,5,6,3,2,7,4,3,4,5,0,7)
def D(n):
    if n<=0:raise ValueError(n)
    while n%10==0:n//=10
    return n%10
def digit(n):
    return B[(n-1)%20] if n%10!=9 else 10-D(2*((n+1)//10))
def original(n):
    m=10
    while True:
        z=sum(pow(n+j,n,m) for j in range(3))%m
        if z:return D(z)
        m*=10
W=[digit(n) if n%500!=499 else 0 for n in range(1,501)]
def bound(shift):
    r=m=0
    for i in range(1000):
        a,b=W[i%500],W[(i+shift)%500]
        r=0 if a and b and a!=b else r+1
        m=max(m,r)
    return m
@cache
def P(n):
    if n<=2:return [1,9,25][n]
    t,s=divmod(n,10)
    return (10-s)*P(t)+s*P(t+1)
def affine(n,a):
    if n<=2*a:return 16*n-7*a
    if n<=3*a:return 9*n+7*a
    return 8*n+10*a
def formula(n):
    if n<=3:return [1,9,40,66][n]
    if n<=20:return 16*n+20
    if n<=100:return 12*n+100
    if n<=500:return 8*n+500
    a=500
    while a*10<=n:a*=10
    return affine(n,a)
def by_template(n):
    ans=Counter()
    for i in range(500):
        chunk=''.join(map(str,(W[(i+j)%500] for j in range(n))))
        if '0' in chunk:
            assert chunk.count('0')==1
            for d in '123456789':ans[chunk.replace('0',d)]+=1
        else:ans[chunk]+=9
    return ans
def circle(s,n):
    z=s+s[:n-1]
    return Counter(z[j:j+n] for j in range(len(s)))
def main():
    assert all(digit(n)==original(n) for n in range(1,45001))
    ds=''.join(str(digit(n)) for n in range(1,45001))
    vals=[bound(i) for i in range(1,500)]
    assert max(vals)==99
    maxim=[i for i in range(1,500) if vals[i-1]==99]
    assert maxim==[100,200,300,400]
    ans={}
    equal=[]
    for n in [*range(1,101),101,250,499,500,501,999,1000,1001,1500]:
        h=circle(ds[:4500] if n<=500 else ds,n)
        assert len(h)==formula(n)
        if n<=500:assert h==by_template(n)
        if len(set(h.values()))==1:equal.append(n)
        if n in [1,2,3,4,20,99,100,101,499,500,501,999,1000,1001,1500]:
            ans[n]=dict(sorted(Counter(h.values()).items()))
    assert equal==[500]
    for n in [*range(1,25000),10**22-1,10**56+103]:
        a=10**(len(str(n))-1)
        assert P(n)==affine(n,a)
        if n>=100:
            t,s=divmod(n,500)
            assert formula(n)==(500-s)*P(t)+s*P(t+1)
    print(json.dumps({"maximum_compatible_run":max(vals),"shifts_at_maximum":maxim,
        "raw_modular_digits":45000,"digit_bytes_sha256":sha256(ds.encode("ascii")).hexdigest(),
        "strictly_equal_frequencies_on_sample_lengths":equal,"sample_histograms":ans,
        "histogram_key":"occurrences in length 4500 circular word through L=500; length 45000 thereafter"},indent=2))
if __name__=="__main__":main()