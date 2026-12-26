"""Reproduce Zixuan He's 2026 P2540 enclosure, checked against published integers."""
from fractions import Fraction as Q
from pathlib import Path
from math import factorial
N=5000
D=1<<80
l=[D]+[0]*N
u=l.copy()
for k in range(1,N+1):
    for j in range(N,k-1,-1):
        l[j]+=l[j-k]//k
        u[j]+=(u[j-k]+k-1)//k

g=min((l[j-1]-u[j],j) for j in range(31,N+1))
assert g==(26937989019780005,4998) and l[30]>u[29]
print('integer minimum and index',g)
print('lower bound for D(q30-q29)',l[30]-u[29])
print('all exceptional j >= 2 below 5001', [j for j in range(2,N+1) if l[j]>u[j-1]])
print('all undecided pairs j >= 2 below 5001', [j for j in range(2,N+1) if l[j]<=u[j-1] and u[j]>=l[j-1]])
assert Q(32,3969)<Q(1,120)
assert Q(1,250)+Q(21,10)*Q(2,119)<Q(1,25)
assert Q(1,25)*(4+Q(6*46,5000))<Q(41,250)
assert Q(12*46,5000)<Q(3,25)
assert 2*(5000**2+1)*6561*Q(2,5)**38<Q(1,1000)
assert Q(5,12)-Q(41,250)-Q(3,25)-Q(1,1000)==Q(79,600)
def exp_upper(x): return 1+x+(x*x/2)/(1-x/3)
assert exp_upper(Q(1,2))<Q(5,3)
assert exp_upper(Q(1))<=Q(11,4)
assert exp_upper(Q(3,8))*exp_upper(Q(1))<Q(24,5)
assert exp_upper(Q(5,8))<2
assert exp_upper(Q(13,25))<2
assert sum(Q(5**k,factorial(k)) for k in range(8))>63
assert 4*(3+Q(5,3)*5)<46
print('rational estimates checked')
