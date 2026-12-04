from typing import List


def exclusive_time(n: int, logs: List[str]) -> List[int]:
    sums = [0] * n
    stack = []
    prev_time = 0

    for log in logs:
        parts = log.split(":")
        fn_id = int(parts[0])
        point = parts[1]
        time = int(parts[2])

        if point == "start":
            if stack:
                sums[stack[-1]] += time - prev_time
            stack.append(fn_id)
            prev_time = time
        else:
            last = stack.pop()
            sums[last] += time - prev_time + 1
            prev_time = time + 1

    return sums