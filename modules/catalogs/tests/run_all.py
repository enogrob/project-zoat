"""Run the structural test suites kept in each ZOAT module."""
import argparse
from pathlib import Path
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--python-only", action="store_true",
                        help="Run Python suites and explicitly skip Ruby suites")
    args = parser.parse_args()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    commands = []
    for directory in sorted((ROOT / "modules").glob("*/tests")):
        if list(directory.glob("test_*.py")):
            commands.append([sys.executable, "-m", "unittest", "discover", "-s",
                             str(directory.relative_to(ROOT))])
    ruby_tests = sorted((ROOT / "modules").rglob("*_test.rb"))
    if ruby_tests and not args.python_only:
        if not shutil.which("ruby"):
            print("Ruby is unavailable. Install Ruby or use --python-only to skip Ruby suites.",
                  file=sys.stderr)
            return 1
        commands.extend(["ruby", str(path.relative_to(ROOT))] for path in ruby_tests)
    elif ruby_tests:
        print("Ruby suites skipped by request.", flush=True)
    if not commands:
        print("No test suites found.", file=sys.stderr)
        return 1
    failed = False
    for command in commands:
        print("Running", " ".join(command), flush=True)
        failed |= subprocess.run(command, cwd=ROOT, env=env).returncode != 0
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
