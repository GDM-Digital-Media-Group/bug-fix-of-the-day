"""Runs every example in episodes/*/ and checks its output.

file.expected next to a file = output must match (for broken.* files the
expected text must appear in the error). No .expected = run and report only.
"""
import os, shlex, subprocess, sys, pathlib

RUNNERS = {
    ".py": ["python3"],
    ".js": ["node"],
    ".cfm": shlex.split(os.environ.get("CFML_CMD", "box execute")),
}

def run(path):
    cmd = RUNNERS[path.suffix] + [str(path)]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    return p.returncode, (p.stdout + p.stderr).strip()

def main(only=None):
    bad = 0
    for path in sorted(pathlib.Path("episodes").glob("*/*/*")):
        if path.suffix not in RUNNERS or path.name.startswith("_") or (only and path.suffix not in only):
            continue
        code, out = run(path)
        exp_file = path.with_suffix(".expected")
        broken = path.stem.startswith("broken")
        if exp_file.exists():
            exp = exp_file.read_text().strip()
            ok = (exp in out and code != 0) if broken else (out.splitlines()[-len(exp.splitlines()):] == exp.splitlines() and code == 0)
        else:
            ok = None
        mark = {True: "PASS", False: "FAIL", None: "INFO"}[ok]
        print(f"{mark} {path} (exit {code})")
        if ok is not True:
            print("    " + out.replace("\n", "\n    ")[:2000])
        bad += ok is False
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
