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
    n1 = int(sys.argv[1])
    m1 = int(sys.argv[2])
    n2 = int(sys.argv[3])
    m2 = int(sys.argv[4])

    path1 = build_path(n1, m1)
    path2 = build_path(n2, m2)

    print(path1 + path2)


if __name__ == "__main__":
    main()
