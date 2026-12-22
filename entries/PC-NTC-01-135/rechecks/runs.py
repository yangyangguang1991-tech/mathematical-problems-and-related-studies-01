"""Exhaust all avoiding sets at small integer cutoffs by propagating exact sums."""
from fractions import Fraction as Q
from math import isqrt

def extend(D,covered,a):
    # A tuple with sum L and k terms hits the window iff D+1 is in [L+1,L+k].
    # Track the maximum k for each base sum L. Unreachable entries are -1.
    new=list(covered)
    for x in range(a,D+1):
        if new[x-a]>=0:
            new[x]=max(new[x],new[x-a]+1)
            if x+new[x]>D:
                return
    return new

def check(D):
    seen=equal=0
    best=Q(0)
    best_set=()
    def visit(A,state):
        nonlocal seen,equal,best,best_set
        if A:
            seen+=1
            B=A[-1]
            H=sum(Q(1,a) for a in A)
            if H>best:
                best,best_set=H,A
            rows=[]
            for a in A:
                if not rows or a>rows[-1][1]+1:
                    rows.append([a,a])
                else:
                    rows[-1][1]=a
            r=len(rows)
            S=sum(Q(y+1-x,x) for x,y in rows)
            assert H<=S and (D+1)*S<=B+1-r
            assert ((D+1)*H==B+1-r)==(len(A)==1 and D==B*B-1)
            expected=False
            d=rows[0][1]-rows[0][0]+1
            for m in range(r,isqrt(D)+1):
                if D==m*(1+(m+1)*d):
                    expected=rows==[[j*(1+m*d),j*(1+(m+1)*d)-1] for j in range(1,r+1)]
                    break
            assert ((D+1)*S==B+1-r)==expected
            equal+=int(expected)
            err=sum(Q(1,a*a) for a in A)
            assert 2*(S-H)+err>=S*S/(r+S)
            # Squared version of (D+1)H + sqrt(2(D+1)) H <= B+1+S+(D+1)err/2.
            diff=B+1+S+(D+1)*(err/2-H)
            assert diff>0 and diff**2>=2*(D+1)*H**2
        for a in range(A[-1]+1 if A else 1,D+1):
            extra=extend(D,state,a)
            if extra is not None:
                visit(A+(a,),extra)
    visit((),[0]+[-1]*D)
    return D,seen,equal,best,best_set

def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    total=tight=0
    for D in range(1,33):
        _,seen,equal,best,witness=check(D)
        total+=seen
        tight+=equal
        if D>=24 or equal:
            print(D,seen,equal,best,witness)
    print("Nonempty avoiding sets and tight run bounds",total,tight)
    from math import fsum,sqrt
    for m in (20,80,320,1280):
        D=m*(2*m+3)
        H=fsum(1/(j*(1+2*m)+s) for j in range(1,m+1) for s in range(2*j))
        print("Illustration only",m,format(sqrt(D)*(1-H),".8f"))

if __name__=="__main__":
    main()
