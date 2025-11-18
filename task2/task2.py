import sys

def main():
    if len(sys.argv) < 3:
        sys.exit(1)

    ellipse_file = sys.argv[1]
    points_file = sys.argv[2]

    try:
        with open(ellipse_file, 'r') as f:
            line1 = f.readline().strip()
            xc, yc = map(float, line1.split())

            line2 = f.readline().strip()
            a, b = map(float, line2.split())

        points = []
        with open(points_file, 'r') as f:
            for line in f:
                line = line.strip()
                if line:
                    x, y = map(float, line.split())
                    points.append((x, y))

        lim = 1e-38

        for x, y in points:
            value = ((x - xc) * (x - xc)) / (a * a) + ((y - yc) * (y - yc)) / (b * b)

            if abs(value - 1) < lim:
                print(0)
            elif value < 1:
                print(1)
            else:
                print(2)

    except FileNotFoundError as e:
        print(f"File not found: {e}")
    except ValueError as e:
        print(f"Invalid number format in file: {e}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()