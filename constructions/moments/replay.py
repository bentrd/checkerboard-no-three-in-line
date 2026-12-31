"""Verify both tables, then all line-plus-site laws at side 28."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys
import verify

if __name__ == "__main__":
    verify.main()
    here = Path(__file__).resolve().parent
    with TemporaryDirectory() as work:
        exe = Path(work) / "flow"
        data = Path(work) / "lines"
        run(["g++", "-std=c++17", "-O3", here / "joint.cpp", "-o", exe], check=True)
        with data.open("w") as out:
            run([sys.executable, "-B", here / "joint.py"], stdout=out, check=True)
        with data.open() as inp:
            run([exe], stdin=inp, check=True)
