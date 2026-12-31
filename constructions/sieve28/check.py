"""Exact four-direction necessary conditions for 43 at side 28."""
from pathlib import Path
import sys
import subprocess
import tempfile
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from prices import words, SUM, DIF, AXIS, verify
from replay import compile_cpp

def run():
    verify()
    A=sorted((d,p) for d,p in words(SUM,[2]*28,43,762) if p<=p[::-1])
    B=sorted((d,q) for d,q in words(DIF,[2]*27,43,762) if q<=q[::-1])
    assert len(A)==10076 and len(B)==16733
    with tempfile.TemporaryDirectory() as tmp:
        exe=compile_cpp(tmp,'sieve28/cert')
        with open(Path(tmp)/'words','w+') as f:
            print(len(A),len(B),file=f)
            for d,p in A+B:
                print(d,*p,file=f)
            f.seek(0)
            subprocess.run([exe,*sys.argv[1:]],cwd=root/'sieve28',stdin=f,check=True)
if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
