"""Integer checks for two digit sequences and a Beatty pair. Run beside beatty.py."""
import json,hashlib
from fractions import Fraction as F
from beatty import enclose, fence

def term_hash(lst):
    return hashlib.sha256(','.join(map(str,lst)).encode('ascii')).hexdigest()

def run():
    l,h,D=enclose(n=30000,m=740,N=2100,places=3020)
    cert=fence(F(D,D+h),F(D,D+l))
    assert cert['guaranteed_through']>=10**1500
    out={}
    for label,base,n in [('A073004',10,2000),('A261178',2,10000)]:
        low=(l*base**(n-1))//D
        high=(h*base**(n-1))//D
        assert low==high
        s=str(low) if base==10 else bin(low)[2:]
        assert len(s)==n and s[0]=='1'
        out[label]=dict(count=n,csv_sha256=term_hash([int(i) for i in s]))
    M=10**1500
    around=[]
    for a,b in [(F(D+l,D),F(D+h,D)),(F(D+h,h),F(D+l,l))]:
        i=F(M+1)//b
        assert i==F(M+1)//a
        vals=[int(j*a) for j in (i,i+1)]
        assert vals==[int(j*b) for j in (i,i+1)]
        assert vals[0]<=M<vals[1]
        around.append([v-M for v in vals])
    assert sum(0 in lst for lst in around)==1
    return dict(e_gamma_decimal_places=3020,e_gamma_scaled_strict_lower=l,
                e_gamma_scaled_strict_upper=h,alpha_farey=cert,
                oeis_digits=out,offsets_at_ten_to_1500=around)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    print(json.dumps(run(),indent=2))
