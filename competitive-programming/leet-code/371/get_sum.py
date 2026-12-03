def get_sum(a: int, b: int) -> int:
    MASK = 0xFFFFFFFF

    while b != 0:
        carry = ((a & b) << 1) & MASK
        a = (a ^ b) & MASK
        b = carry

    return a if a < 0x80000000 else ~(a ^ MASK)