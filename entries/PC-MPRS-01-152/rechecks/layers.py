"""Second enumeration. Label the last odd branch first and allow both signs."""
from collections import Counter
from math import prod
from pathlib import Path
import ast,json

def replay(q,z,rev,sign):
    pairs=list(reversed(rev))
    if sign<0:
        pairs=[(b,a)for a,b in pairs]
    n=len(pairs)+z
    x=-sum((1<<(a+i))*pow(q,-1-i,1<<n) for i,(a,b)in enumerate(pairs))%(1<<n)
    y=x+1
    u,v=[],[]
    for i in range(n):
        if x%2:
            u.append(i-len(u))
            x=q*x+1
        if y%2:
            v.append(i-len(v))
            y=q*y+1
        x//=2
        y//=2
        assert (x==y and len(u)==len(v))==(i+1==n)
    assert u==[p[0]for p in pairs] and v==[p[1]for p in pairs]

def test(t,ref,tab):
    # Generate the divisor set by multiplying subsets, then keep
    # the positive terminal orientation and both accepting signs.
    count=Counter()
    answer={}
    def dfs(a,b,r,path,loops,states):
        count["paths"]+=1
        key=a,b,r
        assert key not in states
        u=path+[(a,b)]
        if r*(q-2)==(1<<a)-(1<<b):
            loops=loops+[len(path)]
        if abs(r)==1 and (len(u)>=3 or loops):
            answer.setdefault(q,Counter())[len(u),len(loops)]+=1
            replay(q,z,u,r)
            count["checks"]+=1
            for h in loops:
                replay(q,z,u[:h]+[u[h]]*3+u[h:],r)
                count["checks"]+=1
        # Modular doubling in the first column. Try all second
        # positions directly if there is more than one possible lift.
        residues={}
        w=1
        for i in range(a+1):
            if i and w==1:
                break
            residues[w]=i
            w=2*w%q
        else:
            i=a+1
        for j in range(b+1):
            target=((1<<j)-2*r)%q
            h=residues.get(target)
            if h is None:
                continue
            for d in range(h,a+1,i):
                val,rem=divmod(2*r+(1<<d)-(1<<j),q)
                assert rem==0
                if (d,j,val)!=key:
                    dfs(d,j,val,u,loops,states|{key})
    for s in range(3,89+17*t):
        assert prod(tab[str(s)])==2**s-1
        vals={1}
        for p in tab[str(s)]:
            vals|={k*p for k in vals}
        for q in sorted(vals):
            m=q.bit_length()-1
            z=2*m+t
            if q<5 or m>=45+8*t or z<s:
                continue
            count["initial"]+=1
            dfs(z,z-s,((1<<s)-1)//q<<(z-s),[],[],set())
    rows={q:[(d,h,n) for (d,h),n in sorted(c.items())] for q,c in answer.items()}
    assert rows==ref,(t,rows,ref)
    print(t,count["initial"],count["paths"],count["checks"],"matched")

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    d=Path(__file__).parent
    tab=json.loads((d/"indices.json").read_text(encoding="ascii"))["indices"]
    lines=(d/"excess.txt").read_text(encoding="ascii").splitlines()
    for t in range(6):
        ref=ast.literal_eval(lines[3*t+2].split("lists ")[1])
        test(t,ref,tab)
if __name__=="__main__":
    main()
