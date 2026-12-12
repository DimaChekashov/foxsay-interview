from typing import List


def num_rabbits(answers: List[int]) -> int:
    answers.sort()
    res = 0
    count = 0

    for i, ans in enumerate(answers):
        if ans == 0:
            res += 1
        elif i == 0 or ans != answers[i - 1] or count == 0:
            res += ans + 1
            count = ans
        else:
            count -= 1

    return res