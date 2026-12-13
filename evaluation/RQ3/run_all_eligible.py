"""Run GPTScan, NumScout, and ScType over the full 74-eligible RQ3 benchmark,
runs 1-3, in one sitting.

This is a pure convenience runner: it just invokes the same commands you'd run
by hand, in sequence, with live output. It adds no new skip/retry logic of its
own -- each underlying script already skips a case once it has a real result
file on disk, and re-attempts a case that previously errored (no result file
was written for it), so Ctrl-C'ing this and re-running it later is safe and
resumes where it left off.

Usage:
    .venv/Scripts/python.exe evaluation/RQ3/run_all_eligible.py
    .venv/Scripts/python.exe evaluation/RQ3/run_all_eligible.py --only numscout
    .venv/Scripts/python.exe evaluation/RQ3/run_all_eligible.py --only gptscan,sctype
    .venv/Scripts/python.exe evaluation/RQ3/run_all_eligible.py --runs run1,run2
"""
import argparse
import subprocess
import sys
import time
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PYTHON = sys.executable

ALL_RUNS = ["run1", "run2", "run3"]

# (tool key, script, extra args) -- gptscan/numscout use --eligible (74 cases:
# annotated + not_detectable); sctype has no --eligible concept, it always
# runs its fixed SCTYPE_CASES set regardless of --run.
JOBS = {
    "gptscan": (SCRIPT_DIR / "run_gptscan.py", ["--eligible"]),
    "numscout": (SCRIPT_DIR / "run_numscout.py", ["--eligible"]),
    "sctype": (SCRIPT_DIR / "run_sctype.py", []),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", help="Comma-separated subset of: gptscan,numscout,sctype "
                                        "(default: all three)")
    parser.add_argument("--runs", help="Comma-separated subset of: run1,run2,run3 "
                                        "(default: all three)")
    args = parser.parse_args()

    tools = args.only.split(",") if args.only else list(JOBS.keys())
    runs = args.runs.split(",") if args.runs else ALL_RUNS

    for tool in tools:
        if tool not in JOBS:
            print(f"[SKIP] unknown tool {tool!r}, expected one of {list(JOBS.keys())}")
            continue
        script, extra_args = JOBS[tool]
        for run in runs:
            cmd = [PYTHON, str(script), "--run", run, *extra_args]
            print(f"\n{'=' * 70}\n[BATCH] {tool} {run}: {' '.join(cmd)}\n{'=' * 70}", flush=True)
            start = time.time()
            # No capture -- inherit stdout/stderr so live progress prints exactly
            # as it would running the command by hand.
            result = subprocess.run(cmd, cwd=str(SCRIPT_DIR.parent.parent))
            elapsed = time.time() - start
            status = "OK" if result.returncode == 0 else f"EXIT {result.returncode}"
            print(f"[BATCH] {tool} {run} finished in {elapsed:.0f}s ({status})", flush=True)

    print("\n[BATCH] All requested tool/run combinations attempted.")


if __name__ == "__main__":
    main()
