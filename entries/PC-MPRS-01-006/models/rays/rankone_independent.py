"""Independent Python-standard-library solver using dyadic isolation and gcd."""
import argparse
import json
import math
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from pathlib import Path


def primitive(vals):
    a=list(vals)
    while a and a[-1]==0:
        a.pop()
    if not a:
        return ()
    div=math.gcd(*a)
    if a[-1]<0:
        div=-div
    return tuple(x//div for x in a)


def rem(a,b):
    while a and len(a)>=len(b):
        shift=len(a)-len(b)
        top,bot=a[-1],b[-1]
        z=[bot*x for x in a]
        for i,y in enumerate(b):
            z[shift+i]-=top*y
        a=primitive(z)
    return a


def polygcd(a,b):
    while b:
        a,b=b,rem(a,b)
    return a


@lru_cache(None)
def nonunit_polynomial(q):
    j,k,l=q
    a=[0]*(l+1)
    a[0]=a[l]=1
    a[j]-=1
    a[k]-=1
    h=[]
    s=0
    for v in a[:-1]:
        s-=v
        h.append(s)
    assert h[-1]==1 and h[0]==-1 and sum(h)==l-j-k
    return tuple(h)


def dyadic_bracket(q,precision):
    j,k,l=q
    unit=1<<precision
    lo,hi=0,2*unit
    while hi-lo>1:
        z=(lo+hi)//2
        if z==unit:
            s=l-j-k
        else:
            s=((1<<(precision*l))+z**l-(z**j<<(precision*(l-j)))
               -(z**k<<(precision*(l-k))))
            if z<unit:
                s=-s
        assert s!=0
        if s<0:
            lo=z
        else:
            hi=z
    return lo


def separate(sparse):
    precision=20
    while True:
        bins=defaultdict(list)
        for q in sorted(sparse):
            bins[dyadic_bracket(q,precision)].append(q)
        groups=[]
        for lo,items in sorted(bins.items()):
            g=nonunit_polynomial(items[0])
            for q in items[1:]:
                g=polygcd(g,nonunit_polynomial(q))
                if not g or g[0]>=0:
                    break
            if not g or g[0]>=0:
                break
            assert g[-1]==1 and g[0]==-1 # gcd of monic algebraic-unit polynomials
            groups.append((lo,items,g))
        else:
            return precision,groups
        precision*=2


def get_model(points):
    directions=set()
    for i,(u,v) in enumerate(points):
        for w,z in points[:i]:
            a,b=z-v,u-w
            g=math.gcd(a,b)
            a,b=a//g,b//g
            directions.add(max((a,b),(-a,-b)))
    records=[]
    for a,b in sorted(directions):
        h=sorted({a*u+b*v for u,v in points})
        h=[v-h[0] for v in h]
        m=len(h)
        pairs=list(combinations_with_replacement(range(m),2))
        relations=[]
        for (u,v),(w,z) in combinations(pairs,2):
            if u==w or v==z:
                continue
            if u<w and v>z:
                out1,out2,in1,in2=u,v,w,z
            elif w<u and z>v:
                out1,out2,in1,in2=w,z,u,v
            else:
                continue
            a1,b1,c1=h[in1]-h[out1],h[in2]-h[out1],h[out2]-h[out1]
            if a1+b1!=c1:
                relations.append(((a1,b1,c1),(out1,out2,in1,in2)))
        records.append((a,b,h,relations))
    return records


def cardinalities(h,eqs):
    # Every nonminimal ordered difference / unordered sum is related directly
    # to its minimal label; recording only the larger in each equal pair suffices.
    m=len(h)
    lost_s=set()
    lost_d=set()
    for a,b,c,d in eqs:
        lost_s.add(max((a,b),(c,d)))
        for i,j in ((a,b),(b,a)):
            for k,l in ((c,d),(d,c)):
                lost_d.add(max((i,k),(l,j)))
                lost_d.add(max((k,i),(j,l)))
    return m*(m+1)//2-len(lost_s),1+m*(m-1)-len(lost_d)


def main(sourcedir,out,flint_full):
    models={}
    alltriples=set()
    for name in ('216','2','3','4','5'):
        path=sourcedir/('model216.json' if name=='216' else 'model_group_'+name+'.json')
        obj=json.loads(path.read_text(encoding='utf-8-sig'))
        points=obj['exponents']
        assert len(set(map(tuple,points)))==len(points)
        assert [2**u*3**v for u,v in points]==obj['input']
        models[name]=get_model(points)
        for a,b,h,eqs in models[name]:
            alltriples.update(q for q,_ in eqs)
    bits,groups=separate(alltriples)
    byq={q:r for r,(_lo,items,_) in enumerate(groups) for q in items}
    denom=1<<bits
    full=None
    if flint_full:
        with open(flint_full,'rt',encoding='ascii') as f:
            full=json.load(f)
        polynomials=full['factor_coefficients_low_to_high']
        lo_to_group={lo:i for i,(lo,items,g) in enumerate(groups)}
        mapping=[]
        for f in polynomials:
            assert f[-1]==1 and f[0]==-1 and sum(f)!=0
            lo,hi=0,denom*2
            while hi-lo>1:
                z=(lo+hi)//2
                v=0
                for i,c in enumerate(reversed(f)):
                    v=v*z+(c<<(bits*i))
                assert v!=0
                if v<0:
                    lo=z
                else:
                    hi=z
            r=lo_to_group[lo]
            # Each certified f has this particular positive root, since it
            # divides the group gcd and the bracket contains a sign change.
            assert rem(groups[r][2],tuple(f))==()
            mapping.append(r)
        assert sorted(mapping)==list(range(len(groups)))
    result={'dyadic_denominator':denom,
            'global_positive_roots':len(groups),'distinct_sparse_equations':len(alltriples),
            'root_witnesses':[[lo,list(items[0])] for lo,items,_ in groups],
            'models':{}}
    for name,ds in models.items():
        lines=[]
        for a,b,h,eqs in ds:
            fibers=defaultdict(list)
            for q,labels in eqs:
                fibers[byq[q]].append(labels)
            special={r:cardinalities(h,e) for r,e in fibers.items()}
            m=len(h)
            baseline=cardinalities(h,[])
            best=max([baseline[0]-baseline[1]]+[s-d for s,d in special.values()])
            pos=[r for r,(s,d) in special.items() if s>d]
            p=len({u+v for u in h for v in h})
            q=len({u-v for u in h for v in h})
            if full:
                rr=next(r for r in full['models'][name]['branches'] if r['direction']==[a,b])
                same={mapping[i]:(s,d) for i,s,d in rr['root_id_sum_diff']}
                assert same==special
            winners=[r for r,(s,d) in sorted(special.items()) if s-d==best]
            lines.append({'direction':[a,b],'m':m,'generic':baseline,'product_quotient':[p,q],
                          'root_count':len(special),'max_nonunit_gap':best,
                          'max_all_gap':max(0,best),'generic_at_max':baseline[0]-baseline[1]==best,
                          'maximizing_root_indices':winners,
                          'positive_root_indices':pos,'dual_root_indices':pos if p>q else []})
        result['models'][name]=lines
        print(name,len(lines),max(t['max_nonunit_gap'] for t in lines),
              min(t['max_nonunit_gap'] for t in lines),flush=True)
    print('global',len(groups),len(alltriples),bits,'compared FLINT',bool(full))
    out.write_text(json.dumps(result,separators=(',',':'))+'\n',encoding='ascii')


if __name__=='__main__':
    here=Path(__file__).resolve().parent
    parser=argparse.ArgumentParser()
    parser.add_argument('--source',type=Path,default=here.parent)
    parser.add_argument('--out',type=Path,default=here/'rankone_independent.json')
    parser.add_argument('--compare-flint',type=Path)
    args=parser.parse_args()
    main(args.source,args.out,args.compare_flint)
