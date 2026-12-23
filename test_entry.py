import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).parent


def run_entry() -> str:
    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
        subprocess.run([sys.executable, str(ROOT / "main.py")], check=True, env=env)
        return (Path(tmp) / "entry.txt").read_text(encoding="utf-8")


def test_gate_and_format():
    text = run_entry()
    assert 1 <= len(text) <= 180, len(text)
    assert text.strip()
    word, _, note = text.partition(". ")
    assert " " not in word and word.isalpha(), word
    assert len(note.split()) <= 8, note.split()
    assert len(note) <= 100, len(note)


def test_deterministic():
    assert run_entry() == run_entry()
