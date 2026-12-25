"""Deterministic-output and field-cap tests for the Eleven Days pitch."""

import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import COMPANY, ENTRY, MESSAGE, PREPARED_ANSWER, PRICE, SELLS, check_limits


def test_field_caps():
    check_limits()
    assert len(COMPANY) <= 40
    assert len(SELLS) <= 160
    assert len(PRICE) <= 60
    assert 40 <= len(MESSAGE) <= 320
    assert len(PREPARED_ANSWER) <= 240
    assert len(ENTRY) <= 1000
    assert "Beto" in ENTRY and "11 days" in ENTRY and "$79" in ENTRY
    assert "http" not in ENTRY
    print(len(ENTRY), "chars")


def run_once(out_dir):
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    proc = subprocess.run(
        [sys.executable, "main.py"],
        capture_output=True,
        env=env,
        cwd=os.path.dirname(os.path.abspath(__file__)),
    )
    assert proc.returncode == 0, proc.stderr.decode()
    with open(os.path.join(out_dir, "entry.txt"), "rb") as fh:
        return proc.stdout, fh.read()


def test_deterministic_twice():
    with tempfile.TemporaryDirectory() as td:
        first = run_once(os.path.join(td, "a"))
        second = run_once(os.path.join(td, "b"))
        assert first == second, "output must be byte-identical across runs"
        assert first[0].decode().strip() == ENTRY
        assert first[1].decode().strip() == ENTRY


if __name__ == "__main__":
    test_field_caps()
    test_deterministic_twice()
    print("OK")
