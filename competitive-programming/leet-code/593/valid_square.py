from typing import List


def valid_square(p1: List[int], p2: List[int], p3: List[int], p4: List[int]) -> bool:
    def dist(a: List[int], b: List[int]) -> int:
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    pts = [p1, p2, p3, p4]
    ds = []

    for i in range(4):
        for j in range(i + 1, 4):
            ds.append(dist(pts[i], pts[j]))

    ds.sort()

    return (
        ds[0] > 0
        and ds[0] == ds[1] == ds[2] == ds[3]
        and ds[4] == ds[5]
        and 2 * ds[0] == ds[4]
    )