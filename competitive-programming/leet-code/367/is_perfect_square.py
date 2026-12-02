def is_perfect_square(num: int) -> bool:
    if num < 2:
        return True

    left = 2
    right = num // 2

    while left <= right:
        mid = (left + right) // 2
        squared = mid * mid

        if squared == num:
            return True
        elif squared < num:
            left = mid + 1
        else:
            right = mid - 1

    return False