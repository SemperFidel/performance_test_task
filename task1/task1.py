import sys

def build_path(n, m):
    path = []
    start = 1

    while True:
        path.append(str(start))
        end = (start + m - 1) % n
        if end == 0:
            end = n
        start = end
        if start == 1:
            break

    return "".join(path)


def main():
    if len(sys.argv) != 5:
        raise Exception("Invalid number of arguments")
    elif not all(arg.isdigit() for arg in sys.argv[1:5]):
        raise Exception("Invalid format of arguments")
    else:
        n1, m1, n2, m2 = map(int, sys.argv[1:5])

    path1 = build_path(n1, m1)
    path2 = build_path(n2, m2)

    print(path1 + path2)

if __name__ == "__main__":
    main()
