def reach_number(target: int) -> int:
    target = abs(target)
    step = 0
    total = 0

    while total < target:
        step += 1
        total += step

    while (total - target) % 2 != 0:
        step += 1
        total += step

    return step
