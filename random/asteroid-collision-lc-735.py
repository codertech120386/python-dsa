from typing import List


class Solution:
    @staticmethod
    def asteroid_collision(asteroids: List[int]) -> List[int]:
        stack = []

        for asteroid in asteroids:
            if stack and asteroid < 0 < stack[-1]:
                diff = asteroid + stack[-1]
                if diff < 0:
                    stack.pop()
                elif diff > 0:
                    asteroid = 0
                else:
                    asteroid = 0
                    stack.pop()
            if asteroid:
                stack.append(asteroid)

        return stack
    # @staticmethod
    # def asteroid_collision(asteroids: List[int]) -> List[int]:
    #     results = [asteroids[0]]
    #
    #     for asteroid in asteroids[1:]:
    #         results.append(asteroid)
    #         while True:
    #             if len(results) > 1 and ((results[-1] < 0 < results[-2]) or (results[-1] > 0 > results[-2])):
    #                 if abs(results[-1]) > abs(results[-2]):
    #                     results.pop(-2)
    #                 elif abs(results[-2]) > abs(results[-1]):
    #                     results.pop()
    #                 else:
    #                     results.pop()
    #                     results.pop()
    #             else:
    #                 break
    #
    #     return results


# n = [5, 10, -5]
# n = [10, 2, -5]
# n = [8, -8]
# n = [-2, -1, 1, 2]
n = [10, 2, -5]
print(Solution.asteroid_collision(n))
