"""Reproduce integer witnesses and check the delivered certificates. Python 3.9+."""
import argparse
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import hashlib
import importlib.util
import json
import re
import subprocess
import sys

root=Path(__file__).resolve().parent
sys.dont_write_bytecode=True

def load(path):
    return json.loads(path.read_bytes())

def images(A):
    return tuple(len({op(a,b) for a in A for b in A}) for op in
                 (lambda a,b:a+b,lambda a,b:a-b,lambda a,b:a*b,lambda a,b:Fraction(a,b)))

def signed_totals(data,name):
    return [sum(row[name].get(str(n),0) for row in data) for n in range(1,8)]

def verify():
    E=[0,2,3,4,7,11,12,14]
    for base in (-2,2):
        assert images([base**e for e in E])[2:]==(26,25)
    assert {a+b for a in E for b in E}==set(range(29))-{1,20,27}
    assert {a-b for a in E for b in E}==set(range(-14,15))-{-13,-6,6,13}
    assert images([1,-2,4,16,-32])[2:]==(11,11)
    flat=load(root/'tables/card_outputs.json')
    assert [sum(r['levels']) for r in flat]==[1,1,2,9,80,1305,36519]
    assert signed_totals(flat,'total')==[1,3,10,85,1430,45070,2465732]
    assert signed_totals(flat,'balanced')==[1,3,2,11,17,121,278]
    assert all(g<=0 for row in flat for g in row['high'].values() if g is not None)
    torsion=load(root/'tables/elem2_all_labels.json')
    assert torsion['rows'][-1]['physical']==125134181
    assert all(s['positive']==0 for row in torsion['rows'] for s in row['byRank'])
    S=load(root/'smooth288.json')
    assert [images(a) for a in S]==[
        (79,125,60,59),(91,147,64,63),(81,129,60,59),
        (83,135,60,59),(96,155,68,67),(81,129,60,59)
    ]
    assert sorted(max(a) for a in S)==[216,216,288,288,288,288]
    assert {tuple(a) for a in S if max(a)==216}=={tuple(a) for a in S if max(a)-min(a)==214}
    prime5=load(root/'interval/rank2_prime5.json')
    independent=load(root/'tables/prime5.json')
    assert len(prime5)==16 and min(map(max,prime5))==640
    assert sorted(prime5)==sorted(r['set'] for r in independent['smooth_hits_to_1000'])
    common={5,8,10,25,32,100,128,320,400,640}
    sharp={tuple(sorted(common|{x})) for x in (20,160)}
    assert {tuple(a) for a in prime5 if max(a)==640}==sharp
    assert all(images(a)[2:]==(48,47) for a in sharp)

def run_job(part):
    with TemporaryDirectory(prefix="finite-") as directory:
        tmp=Path(directory)
        subprocess.run(["pwsh","-NoProfile","-File",str(root/"enumerate.ps1"),part,str(tmp)],check=True)
        if part=="flats":
            observed=(tmp/"rowspaces.txt").read_text(encoding="utf-8-sig")
            expected=(root/"rowspaces.txt").read_text(encoding="utf-8-sig")
            def clean(s):
                return [row.strip() for row in s.splitlines()
                        if row.strip() and "elapsed" not in row.lower()]
            assert clean(observed)==clean(expected)
        elif part=="interval":
            assert load(tmp/'smooth288.json')==load(root/'smooth288.json')
            assert load(tmp/'prime5.json')==load(root/'interval/rank2_prime5.json')
            assert 'hits=0' in (tmp/'diam213.txt').read_text().splitlines()[-1]
            assert 'hits=2' in (tmp/'diam214.txt').read_text().splitlines()[-1]
            actual={tuple(map(int,re.search(r'set=([0-9,]+)',line)[1].split(','))) for line in
                    (tmp/'diam214.txt').read_text().splitlines() if line.startswith('MPTQ ')}
            assert actual=={tuple(a) for a in load(root/'smooth288.json') if max(a)==216}
            assert 'successful_sets=0' in (tmp/'endpoint55.txt').read_text().splitlines()[-1]
            assert 'MPTQ=0' in (tmp/'unrestricted50.txt').read_text().splitlines()[-1]
        elif part=="widths":
            for name,nodes in [('all55.txt',10908947006),('prefix58.txt',549936768),('prefix63.txt',3015899123)]:
                lines=(tmp/name).read_text().splitlines()
                assert 'MPTQ=0' in lines[-1] and f'exact_nodes={nodes} ' in lines[-2]


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser=argparse.ArgumentParser()
    parser.add_argument("part", nargs="?", choices=["flats","interval","widths"])
    args=parser.parse_args()
    verify()
    if args.part:
        run_job(args.part)
    print("Compared the integer witnesses and stored classification totals.")
    if args.part:
        print("Recomputed and checked", args.part)
