"""Check the definitions and constructions for Shiu's maximum.

Standard-library Python only. No finite computation proves the asymptotic.
"""
from pathlib import Path
import math,json,hashlib

def factors(n):
    out={}; p=2
    while p*p<=n:
        while n%p==0: out[p]=out.get(p,0)+1; n//=p
        p+=1
    if n>1:out[n]=out.get(n,0)+1
    return out

def vp_factorial(n,p):
    s=0
    while n: n//=p; s+=n
    return s

def digit_sum(n,p):
    s=0
    while n: n,r=divmod(n,p); s+=r
    return s

def primes_to(n):
    sieve=bytearray(b'\x01')*(n+1);sieve[:2]=b'\x00\x00'
    for p in range(2,math.isqrt(n)+1):
        if sieve[p]:sieve[p*p::p]=b'\x00'*(((n-p*p)//p)+1)
    return [p for p in range(2,n+1) if sieve[p]]

def small_checks():
    rows=[]
    for n in range(2,201):
        f=factors(n); q=math.factorial(n); brute=0
        while q%n==0: q//=n; brute+=1
        formula=min(vp_factorial(n,p)//e for p,e in f.items())
        assert brute==formula
        rows.append(formula)
    return {'range':[2,200],'cases':len(rows),'method':'Repeated exact division of n! compared with prime valuations','sha256_values':hashlib.sha256(json.dumps(rows).encode()).hexdigest()}

def near_x_case(exponent,multiplier):
    x=multiplier*10**exponent
    lx=exponent*math.log(10)+math.log(multiplier)
    # A generous fixed epsilon=3 makes these finite examples enter the
    # construction range; the proof lets epsilon tend to zero only after x.
    t=math.ceil(4*lx/math.log(lx))
    ps=primes_to(t+1); caps={p:t//(p-1) for p in ps if p>=5}
    Y=x//(1<<(t//2));d=1;f={};stopped=False
    for p,e in caps.items():
        for _ in range(e):
            if d*p>Y: stopped=True;break
            d*=p;f[p]=f.get(p,0)+1
        if stopped:break
    assert stopped and Y//(t+1)<d<=Y
    H=math.floor(t*math.log(2)/(4*math.log(3)))
    best=0;ab=None;power3=1
    for b in range(H+1):
        quotient=x//(d*power3)
        a=quotient.bit_length()-1
        assert 0<=a<=t and 2*b<=t
        n=d*(1<<a)*power3
        if n>best:best=n;ab=(a,b)
        power3*=3
    a,b=ab;f[2]=a;f[3]=b;f={p:e for p,e in f.items() if e}
    assert math.prod(p**e for p,e in f.items())==best<=x
    T=max(e*(p-1) for p,e in f.items());assert T<=t
    valuations={p:vp_factorial(best,p) for p in f}
    for p,v in valuations.items():assert v==(best-digit_sum(best,p))//(p-1)
    m=min(v//f[p] for p,v in valuations.items())
    assert best//T-best.bit_length()-3<=m<=best//T
    # Integer ratios avoid conversion of huge integers to floating point.
    scale=10**15
    ratio=(best*scale//x)/scale
    mr=(m*scale//x)/scale*lx/math.log(lx)
    return {'x':f'{multiplier}*10^{exponent}','construction_epsilon':3,'t':t,'a':a,'b':b,'T':T,'n_over_x_rounded_down':ratio,'normalized_m_diagnostic':mr,'factorization':{str(p):e for p,e in sorted(f.items())},'n_mod_1000000007':best%1000000007,'exact_checks_passed':True}

if __name__=='__main__':
    small=small_checks()
    cases=[near_x_case(e,m) for e in [16,64,256,1024,2048] for m in [1,3]]
    report={'status':'supplementary_checks_passed','small_definition_checks':small,'construction_cases':cases,'case_count':len(cases),'limits':'The finite cases illustrate the definitions and constructions. The article proves the asymptotic estimate.'}
    dest=Path(__file__).with_name('factorial_maximum_exact_checks.json')
    dest.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'small_cases':small['cases'],'large_cases':len(cases),'minimum_n_over_x':min(r['n_over_x_rounded_down'] for r in cases),'maximum_decimal_exponent':max([16,64,256,1024,2048]),'status':report['status']},indent=2))
