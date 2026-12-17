"""Compile every Python source file using the interpreter running this test.

CI runs the suite on Python 3.11, the declared minimum, so this catches syntax
that a newer local interpreter might accept but Python 3.11 cannot parse.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIRS = ("src", "tests", "benchmark")


def test_all_python_sources_compile_on_current_interpreter():
    checked = 0
    for source_dir in SOURCE_DIRS:
        for path in sorted((ROOT / source_dir).rglob("*.py")):
            compile(path.read_text(), str(path), "exec")
            checked += 1
    assert checked > 20, f"only scanned {checked} files — the guard is not covering the project"
