class Solution:
    @staticmethod
    def first_missing_nunber(A):
        sorted_nums_list = sorted(A)
        prev_number = float("infinity")
        counter = 1

        for i in range(len(sorted_nums_list)):
            if prev_number == sorted_nums_list[i]:
                continue
            if sorted_nums_list[i] != counter:
                return counter
            prev_number = sorted_nums_list[i]
            counter += 1

        return sorted_nums_list[-1] + 1


# a = [1, 3, 6, 4, 1, 2]
a = [1, 2, 3]
print(Solution.first_missing_nunber(a))
