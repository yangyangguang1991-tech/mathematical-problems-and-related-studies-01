from math import comb
from functools import lru_cache
import json,pathlib
@lru_cache(None)
def T(n,k):
    return sum(comb(n,i)**2*comb(n+k-i,k-i) for i in range(min(n,k)+1))
@lru_cache(None)
def A(n):
    assert n>=1
    return sum(comb(n,k)**2*comb(n+k,k)**2*T(n-1,k) for k in range(n+1))
@lru_cache(None)
def B(n):
    return sum(comb(n,k)**2*comb(n+k,k)**2*T(n,k) for k in range(n+1))
primes=[p for p in range(2,44) if all(p%d for d in range(2,int(p**.5)+1))]
checks=[]
for p in primes:
    for n in range(1,9):
        assert A(n*p-1)%p==B(n-1)%p
        for l in range(n):assert T(n*p-2,l*p)%p==T(n-1,l)%p
        checks.append({'p':p,'n':n,'residue':A(n*p-1)%p})
assert A(1)==5 and B(1)==13 and A(9)==1396511202452212733
assert (A(9)-A(1))%125==103
for p in primes:
    if p>=5:assert (A(2*p-1)-A(1))%p==8%p!=0
out={'shifted_reduction_checks':len(checks),'row_reduction_checks':len(primes)*sum(range(1,9)),
     'prime_range':primes,'index_multiplier_range':[1,8],
     'witness':{'p':5,'n':2,'r':1,'a9':A(9),'a1':A(1),'difference_mod_125':103},
     'meaning':'Finite checks of transcription; the text gives a complete elementary proof for all primes and indices.'}
pathlib.Path(__file__).with_name('shifted_congruence_exact_checks.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
