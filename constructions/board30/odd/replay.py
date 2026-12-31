"""Recompute the optional bounded exchange search. Requires GCC and AVX-512."""
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory
from check import folder, read, main


def indices(count):
    P = read(0,count)
    def encode(Q):
        return tuple(sorted(15*x+y//2 for x,y in Q))
    A = encode(P)
    B = encode((y,x) for x,y in P)
    return min(A,B,tuple(sorted(449-i for i in A)),tuple(sorted(449-i for i in B)))


if __name__ == "__main__":
    main()
    labels = (20,15,21,"20b")
    data = "".join("45 " + " ".join(map(str,indices(n)))+"\n" for n in labels)
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/"exchange"
        check_call(["g++","-std=c++17","-O3","-march=native",str(folder/"exchange.cpp"),"-o",str(exe)])
        result = check_output([str(exe),"8","46"],input=data,text=True)
    print(result)
    rows = result.splitlines()
    assert len(rows)==4
    expected = [(2,52,1089,24649),(3,96,2350,49559),(0,25,615,13706),(0,9,381,10694)]
    for i,line in enumerate(rows):
        prefix = line.split()
        assert prefix[:2]==[str(i+1),"checked"]
        assert list(map(int,prefix[2:10]))==[0,0,0,0,*expected[i]]
