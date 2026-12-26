"""Two interval sweeps for disjoint integer geometric progressions."""
from fractions import Fraction as F
from math import gcd, prod

P=(3,5,7,11,13,17,19,23,29,31)
M=100000


def smooth(d):
    for p in P:
        while d%p==0:d//=p
    return d==1


def generate():
    triples=[];events={1,M+1}
    for e in (1,2):
        for a in range(3,P[-1]+1,2):
            for b in range(1,a,2):
                if gcd(a,b)!=1 or e*a*a>=4*b*b:continue
                for d in range(1,M//(e*a*a)+1,2):
                    if not smooth(d):continue
                    x=e*d*b*b;y=e*d*a*b;z=e*d*a*a;upper=min(4*d*b*b,M+1)
                    assert y*y==x*z and x<y<z<upper
                    triples.append((x,y,z,upper));events.update((z,upper))
    events=sorted(events)
    gains=[F(0),F(0)]
    improved=0
    for lo,hi in zip(events,events[1:]):
        active=[(x,y,z) for x,y,z,u in triples if z<=lo<u]
        used=set()
        for x,y,z in active:
            if x not in used and y not in used and z not in used:
                used.update((x,y,z))
        count=len(used)//3
        assert len(used)==3*count
        # Enumerate all longer chains by extending admissible windows.
        nxt={(x,y):z for x,y,z in active}
        assert len(nxt)==len(active)
        lines=[]
        for x,y,z in active:
            chain=[x,y,z]
            lines.append(tuple(chain))
            while (chain[-2],chain[-1]) in nxt:
                chain.append(nxt[chain[-2],chain[-1]])
                assert chain[-2]**2 == chain[-3]*chain[-1]
                lines.append(tuple(chain))
        # For equal lengths try the original order and numerical order.
        best=count
        for order in (sorted(lines,key=lambda a:-len(a)),
                      sorted(lines,key=lambda a:(-len(a),a)),
                      sorted(lines,key=lambda a:(len(a),a),reverse=True)):
            used=set()
            total=0
            for line in order:
                if used.isdisjoint(line):
                    used.update(line)
                    total+=len(line)-2
            best=max(total,best)
        improved+=best>count
        weight=F(1,lo)-F(1,hi)
        gains[0]+=count*weight
        gains[1]+=best*weight
    density=prod(F(p-1,p) for p in (2,*P))
    baseline,upper=[F(3,8)-density*gain/2 for gain in gains]
    assert len(triples)==5202 and len(events)==2500
    assert baseline==F(308769262140412152456726832059140992227652198301,
                       841460157614645536293278816982636637192948875000)
    assert upper<baseline and baseline*F(272520,100000)<1
    assert upper==F(938267639610326223143544078737904699707149707483438179,
                    2559976761891508959001651024742726389242019941259125000)
    assert improved==2415 and upper*F(27284078,10000000)<1
    print(len(triples),len(events)-1,improved)
    for value in (baseline,upper):
        print(value, (10**8)//value)


if __name__ == '__main__':
    generate()
