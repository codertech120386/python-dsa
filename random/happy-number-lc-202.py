class Solution:
    @staticmethod
    def is_happy(n: int) -> bool:
        result = 0
        visit_set = set()
        while result != 1:
            result = 0
            nums_array = [int(x) for x in str(n)]

            n, result = Solution.get_result(n, nums_array, result)
            if n in visit_set:
                return False
            visit_set.add(n)

        return True

    @staticmethod
    def get_result(n, nums_array, result):
        for num in nums_array:
            result += num * num
        n = result
        return n, result


number = 2
print(Solution.is_happy(number))
