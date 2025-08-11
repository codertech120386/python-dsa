class Solution:
    @staticmethod
    def powx_n(x: float, n: int) -> float:
        def helper(num: float, power: int):
            if num == 0:
                return 0
            if power == 0:
                return 1

            res = helper(num, power // 2)
            res = res * res

            return num * res if power % 2 == 1 else res

        result = helper(x, abs(n))

        return result if n >= 0 else 1 / result


# m = 2.0000
# exp = 10
# m = 2.1000
# exp = 3
m = 2.0000
exp = -2
print(Solution.powx_n(m, exp))
