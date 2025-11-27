import sys
import os
from decimal import Decimal

def calculate_point_position(a, b, x, x0, y, y0):
    expr = ((x - x0) ** 2) / (a ** 2) + ((y - y0) ** 2) / (b ** 2)
    if expr == 1:
        return 0
    elif expr < 1:
        return 1
    else:
        return 2

def main():
    if len(sys.argv) != 3:
        raise Exception("Invalid number of arguments")

    if not os.path.isfile(sys.argv[1]) or not os.path.isfile(sys.argv[2]):
        raise FileNotFoundError

    with open(sys.argv[1], "r") as f:
        x0, y0 = map(Decimal, f.readline().split())
        a, b = map(Decimal, f.readline().split())

    with open(sys.argv[2], "r") as f:
        for line in f:
            if not line.strip():
                continue

            x, y = map(Decimal, line.split())

            res = calculate_point_position(a, b, x, x0, y, y0)
            print(res)

if __name__ == "__main__":
    main()