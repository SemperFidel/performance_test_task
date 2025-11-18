import sys

def min_moves_to_equal(nums):
    nums_sorted = sorted(nums)
    n = len(nums_sorted)

    if n % 2 == 1:
        median = nums_sorted[n // 2]
    else:
        median = (nums_sorted[n//2 - 1] + nums_sorted[n//2]) // 2

    moves = sum(abs(x - median) for x in nums_sorted)
    return moves

def main():
    if len(sys.argv) < 2:
        print("File not set.")
        return

    filename = sys.argv[1]

    try:
        with open(filename, "r") as f:
            nums = [int(line.strip()) for line in f if line.strip()]
    except:
        print("Can't read file.")
        return

    moves = min_moves_to_equal(nums)

    if moves <= 20:
        print(moves)
    else:
        print("Can't equalize numbers in 20 moves.")

if __name__ == "__main__":
    main()
