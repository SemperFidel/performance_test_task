import os
import sys

def get_min_moves(nums):
    res = 0
    mean  = sum(nums) / len(nums)
    for i in nums:
        res += abs(i - mean)
    if res > 20:
        print("Can't equalize numbers in 20 moves")
        return 0
    else:
        return res

def main():
    if len(sys.argv) != 2:
        raise Exception("Incorrect number of arguments")
    if not os.path.isfile(sys.argv[1]):
        raise FileNotFoundError

    with open(sys.argv[1]) as f:
        nums = []
        for line in f:
            for item in line.split():
                if item.isdigit():
                    nums.append(int(item))
        print(get_min_moves(nums))

if __name__ == "__main__":
    main()