"""Exhaustive first balanced coalescence by binary lifting. Python 3.11+."""
from math import gcd
from sys import argv

def step(q,x):
    return (q*x+1)//2 if x&1 else x//2

def order(q):
    if q<3 or q%2==0:
        raise ValueError(q)
    t, r = 2, 1
    while t!=1:
        t = 2*t%q
        r+=1
    return r

def trace(q,root,n):
    x,y=root,root+1
    a,b=[],[]
    for j in range(n):
        if x&1:a.append(j)
        if y&1:b.append(j)
        x,y=step(q,x),step(q,y)
        if x==y and len(a)==len(b):
            return (j+1,x,a,b)
    return None

def search(q,depth):
    r=order(q)
    powers=[q**j for j in range(depth+r+2)]
    todo=[(0,0,0,1,0,0)]
    seen=[0]*(depth+1)
    solutions=[]
    while todo:
        t,x,u,v,i,j=todo.pop()
        seen[t]+=1
        if i!=j:
            # The path ahead in odd steps must take the even branch r times.
            a,b,h,k=(u,v,i,j) if i>j else (v,u,j,i)
            root=x
            for w in range(t,t+r):
                if a&1:
                    a+=powers[h]
                    b+=powers[k]
                    root+=1<<w
                a//=2
                if b&1:
                    b=(q*b+1)//2
                    k+=1
                    if k>h:
                        break
                else:
                    b//=2
            if h==k and a==b:
                check=trace(q,root,t+r)
                if check and check[0]==t+r:
                    solutions.append((t+r,root,check[1],len(check[2])))
        if t==depth:
            continue
        for bit in (0,1):
            a=u+bit*powers[i]
            b=v+bit*powers[j]
            todo.append((t+1,x+(bit<<t),step(q,a),step(q,b),i+(a&1),j+(b&1)))
    if seen != [1<<t for t in range(depth+1)]:
        raise AssertionError("incomplete tree")
    return r,sum(seen)-1,sorted(solutions)

def run(q,depth):
    r,count,rows=search(q,depth)
    print("q",q,"order",r,"through step",r+depth,"nonempty prefixes",count,flush=True)
    print("first-time classes (step, residue, value, odd count)",rows,flush=True)
    for n,x,_,_ in rows:
        print("odd positions",trace(q,x,n)[2:],flush=True)
    return rows

if __name__=="__main__":
    if len(argv)==3:
        run(int(argv[1]),int(argv[2]))
    else:
        if run(25,17)!=[(37,133623303941,148351668663,8)]:
            raise ArithmeticError(25)
        if run(29,19)!=[(47,86354424482934,258139685680069,10)]:
            raise ArithmeticError(29)
