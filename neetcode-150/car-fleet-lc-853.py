from typing import List


class Solution(object):
    @staticmethod
    def car_fleet(target: int, position: List[int], speed: List[int]) -> int:
        pairs = [[pos, sp] for pos, sp in zip(position, speed)]

        stack = []

        for p, s in sorted(pairs)[::-1]:
            stack.append((target - p) / s)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()

        return len(stack)


tgt = 12
posi = [10, 8, 0, 5, 3]
spe = [2, 4, 1, 1, 3]
print(Solution.car_fleet(tgt, posi, spe))
