"""Verify unimodular equivalences, then check each distinct bivariate model once."""
from itertools import permutations
from pathlib import Path
import argparse
import json

from rational_models import exponents,verify_shape

CHU=[
  [12,27,36,96,108,144,162,243,648,864,1944],
  [8,18,32,36,48,216,324,432,486,864,1944],
  [4,9,12,32,36,48,54,81,216,288,648],
  [1,6,8,9,24,72,108,288,324,432,2592],
  [3,18,24,27,72,108,324,864,972,1296,7776],
]

def canonical_model(values):
    E=list(map(exponents,values))
    images=[]
    for (i,j),(a,b),(c,d) in permutations(E,3):
        A,B,C,D=a-i,b-j,c-i,d-j
        det=A*D-B*C
        if abs(det)!=1:continue
        points=sorted((((u-i)*D-(v-j)*C)//det,((v-j)*A-(u-i)*B)//det) for u,v in E)
        images.append(points)
    if not images:raise ArithmeticError('No unimodular reference triangle')
    return tuple(min(images))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--group',type=int)
    parser.add_argument('--directory',type=Path,default=Path(__file__).parent)
    args=parser.parse_args()
    groups={}
    vals=json.loads((args.directory/'smooth288.json').read_text())+CHU
    for i,values in enumerate(vals):
        groups.setdefault(canonical_model(values),[]).append(i+1)
    print(list(groups.values()),flush=True)
    if args.group is not None:
        inds=list(groups.values())[args.group-1]
        A=vals[inds[0]-1]
        result=verify_shape(A)
        result['input_indices']=inds
        (args.directory/('model_group_%d.json'%args.group)).write_text(json.dumps(result,indent=2)+'\n')
