"""Emit the exact integer side-28 data for joint.cpp."""
from verify import read, lines


def emit():
    if not __debug__:
        raise SystemExit("Enable assertions")
    points, k, D, Y = read()
    assert k == 43
    L = lines(points)
    print(D, len(L))
    for row in Y:
        print(*row)
    for line in L:
        print(len(line), *line)


if __name__ == "__main__":
    emit()
