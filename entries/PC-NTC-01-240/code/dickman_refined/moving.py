"""Test the moving minimum deep into the asymptotic regime, without simulation."""
from check import D,g,b,c,S,G2,pi,phase,A
import json
def run():
    M=14000
    scale=10**38
    v=[0,scale]+[0]*(M-1)
    for k in range(2,M+1):
        for i in range(M,k-1,-1):
            v[i]+=v[i-k]//(k-1)
    d=[D(q)/scale-c for q in v]
    result=[]
    for n in (1000,10000,100000,1000000,10000000,20000000,50000000):
        # M(delta)=sum |negative d|-sum of finite excesses above delta
        # Asymptotic proxy for c - n exp(-H_n), via harmonic expansion.
        n=D(n)
        delta=c*(1-(-1/(2*n)+1/(12*n**2)-1/(120*n**4)+1/(252*n**6)).exp())
        x=delta.sqrt()**(-1)
        y=x.ln()+g
        where=[j for j in range(M+1) if d[j]<-delta]
        assert max(where)<M-20
        observed=(S+c*b)/2+sum((d[j]+delta) for j in where)
        oscillation=(observed-1/x-(D(15)/4-y/2)/x**2)*x**3+2*y-D(25)/6+pi*pi/3+9*G2/4
        target=phase(x+4-y)
        result.append(dict(n=int(n),last=max(where),observed=format(oscillation,'.14f'),
                           expected=format(target,'.14f'),difference=format(oscillation-target,'.14f')))
    return dict(diagnostic_only=True,limit=M,phase=result)
if __name__=='__main__':print(json.dumps(run(),indent=2))
