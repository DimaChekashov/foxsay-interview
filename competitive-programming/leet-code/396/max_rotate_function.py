from typing import List


def max_rotate_function(nums: List[int]) -> int:
    n = len(nums)
    total_sum = sum(nums)
    f = sum(i * val for i, val in enumerate(nums))
    max_f = f

    for i in range(1, n):
        f = f + total_sum - n * nums[n - i]
        max_f = max(max_f, f)

    return max_f