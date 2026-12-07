

#!/usr/bin/env python3
from typing import List, Tuple

def max_subarray_bruteforce_full(nums: List[int]) -> Tuple[int, Tuple[int, int], List[int]]:
    """
    Brute-force O(n^2) maximum subarray using a running sum.
    Returns: (max_sum, (start_index, end_index), subarray_list)
    """
    n = len(nums)
    if n == 0:
        return 0, (-1, -1), []

    # Initialize with the first element so all-negative arrays are handled correctly
    max_sum = nums[0]
    best_i = best_j = 0

    for i in range(n):
        current_sum = 0
        for j in range(i, n):
            current_sum = current_sum + nums[j]               # extends subarray [i..j-1] to [i..j]
            if current_sum > max_sum:
                max_sum = current_sum
                best_i, best_j = i, j

    return max_sum, (best_i, best_j), nums[best_i:best_j+1]


# Demo
if __name__ == "__main__":
    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    max_sum, (l, r), subarr = max_subarray_bruteforce_full(arr)
    print("Input:", arr)
    print("Max Sum:", max_sum)                 # 6
    print("Indices:", (l, r))                  # (3, 6) for [4, -1, 2, 1]
    print("Subarray:", subarr)                 # [4, -1, 2, 1]
