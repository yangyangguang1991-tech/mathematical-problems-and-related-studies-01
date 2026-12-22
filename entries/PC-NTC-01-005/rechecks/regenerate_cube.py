"""Build perfect matchings independently and compare classifications."""
from pathlib import Path
import json

def matching(n):
    right=[0]*(n+1)
    cubes=[]
    j=2
    while j**3<=2*n:
        cubes.append(j**3)
        j+=1
    edges={i:[s-i for s in reversed(cubes) if 1<=s-i<=n] for i in range(1,n+1)}
    # Search for an augmenting path from each unmatched vertex.
    for start in sorted(edges,key=lambda x:(len(edges[x]),-x)):
        seen={start}
        queue=[start]
        pred={}
        terminal=0
        for i in queue:
            for r in edges[i]:
                if r in pred:continue
                pred[r]=i
                if right[r]==0:
                    terminal=r
                    break
                if right[r] not in seen:
                    queue.append(right[r])
                    seen.add(right[r])
            if terminal:break
        if not terminal:
            # Check the strict deficit directly.
            assert set(pred)=={j for i in seen for j in edges[i]}
            assert len(pred)<len(seen)
            return False
        inverse={x:r for r,x in enumerate(right) if x}
        while terminal:
            i=pred[terminal]
            right[terminal]=i
            terminal=inverse.get(i,0)
    assert set(right[1:])==set(range(1,n+1))
    assert all(y+right[y] in cubes for y in range(1,n+1))
    return True

if __name__=="__main__":
    folder=Path(__file__).resolve().parent.parent
    file=folder/'support/set-01/a006063_certificates.json'
    rows=json.loads(file.read_bytes())['records']
    result=[n for n in range(1,365) if matching(n)]
    assert result==[r['n'] for r in rows if 'permutation' in r]
    assert result[47:50]==[171,173,174]
    assert result[48:]==list(range(173,365))
    assert len(result)==240
    print('Admissible below 173',result[:48])
    print('Permutations',len(result),'strict deficits',364-len(result))
