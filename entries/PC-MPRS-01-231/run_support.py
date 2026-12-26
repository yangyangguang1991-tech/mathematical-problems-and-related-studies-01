"""Repeat the supplementary calculations from a clean temporary directory."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true",
                        help="include jobs requiring additional packages or Node.js")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    jobs = json.loads((root / "SUPPORT.json").read_text(encoding="utf-8"))
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    env.pop("PYTHONPATH", None)
    ran = 0
    for job in jobs:
        file = root / job["path"]
        optional = job["engine"] == "node" or job["requires"]
        if optional and not args.all:
            print("Skipped optional calculation", job["path"])
            continue
        engine = ["node"] if job["engine"] == "node" else [sys.executable, "-X", "utf8", "-B"]
        command = engine + [file.name] + job["args"]
        with tempfile.TemporaryDirectory(prefix="mprs-") as temporary:
            folder = shutil.copytree(file.parent, Path(temporary) / "inputs")
            print("Running", job["path"], *job["args"], flush=True)
            subprocess.run(command, cwd=folder, check=True, env=env)
        ran += 1
    print(f"Finished {ran} of {len(jobs)} listed calculations.")


if __name__ == "__main__":
    main()
