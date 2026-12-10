from typing import List


class Node:
    def __init__(self, val: bool, is_leaf: bool, top_left=None, top_right=None, bottom_left=None, bottom_right=None):
        self.val = val
        self.is_leaf = is_leaf
        self.top_left = top_left
        self.top_right = top_right
        self.bottom_left = bottom_left
        self.bottom_right = bottom_right


def construct(grid: List[List[int]]) -> "Node":
    def build(x: int, y: int, size: int) -> "Node":
        if size == 1:
            return Node(grid[x][y] == 1, True)

        half = size // 2
        top_left = build(x, y, half)
        top_right = build(x, y + half, half)
        bottom_left = build(x + half, y, half)
        bottom_right = build(x + half, y + half, half)

        if (
            top_left.is_leaf
            and top_right.is_leaf
            and bottom_left.is_leaf
            and bottom_right.is_leaf
            and top_left.val == top_right.val == bottom_left.val == bottom_right.val
        ):
            return Node(top_left.val, True)

        return Node(False, False, top_left, top_right, bottom_left, bottom_right)

    return build(0, 0, len(grid))