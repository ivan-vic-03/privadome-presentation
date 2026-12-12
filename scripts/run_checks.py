#!/usr/bin/env python3
"""Run every check of the repository and report which ones fail."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKS = [
    "lint_slides.py",
    "check_refs.py",
    "check_numbers.py",
    "check_fixed_point.py",
    "check_geometry.py",
    "check_leakage.py",
    "check_artifact.py",
    "check_contrast.py",
]


def main() -> int:
    failed = []
    for name in CHECKS:
        print(f"\n=== {name}", flush=True)
        if subprocess.run([sys.executable, str(ROOT / "scripts" / name)], cwd=ROOT).returncode:
            failed.append(name)
    print("\n" + ("FAILED: " + ", ".join(failed) if failed else "all checks passed"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
