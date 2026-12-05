import random
from collections import defaultdict
from typing import List


class Solution:
    def __init__(self, nums: List[int]):
        self.map = defaultdict(list)
        for i, val in enumerate(nums):
            self.map[val].append(i)

    def pick(self, target: int) -> int:
        indices = self.map[target]
        return random.choice(indices)