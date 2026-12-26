"""Replay an entry's local computations in a temporary copy."""
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copytree
import argparse
import json
import os
import subprocess
import sys

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--all", action="store_true", help="also run optional NumPy jobs")
args = parser.parse_args()
env = os.environ.copy()
env.pop("PYTHONOPTIMIZE", None)
env.pop("PYTHONPATH", None)
with TemporaryDirectory(prefix="mprs-") as tmp:
    base = copytree(root / "code", Path(tmp) / "code")
    jobs = json.loads((root / "COMMANDS.json").read_text(encoding="utf-8"))
    for job in jobs:
        if job["optional"] and not args.all:
            print("Skipped optional calculation", job["path"])
            continue
        program = (base / job["path"]).resolve()
        if not program.is_relative_to(base):
            raise ValueError(program)
        print("Running", job["path"], flush=True)
        subprocess.run([sys.executable, "-B", "-X", "utf8", program.name, *job["args"]],
                       check=True, cwd=program.parent, env=env)
