"""Rebuild the rational projection for one model or all five."""
import argparse
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Assertions are required.")
home=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(home/"support/set-01"))
from rational_models import verify_shape
directory = home/"parameters" if (home/"parameters").exists() else home/"models"
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("group",type=int,nargs="?",choices=range(1,6))
arg=parser.parse_args()
for k in ([arg.group] if arg.group else range(1,6)):
    p=directory/("model216.json" if k==1 else f"model_group_{k}.json")
    recorded=json.loads(p.read_bytes())
    actual=json.loads(json.dumps(verify_shape(recorded["input"])))
    for key in actual:
        if key!="max_example":
            assert actual[key]==recorded[key],(k,key)
    assert actual["max_example"][-2]-actual["max_example"][-1]==actual["max_checked_gap"]
    print("Reproduced rational class",k,actual["max_checked_gap"],flush=True)
