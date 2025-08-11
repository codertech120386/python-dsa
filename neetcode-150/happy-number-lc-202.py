class Solution:
    @staticmethod
    def happy_number(n: int) -> bool:
        visited_nums_set = set()
        current_num_string = str(n)

        while True:
            total = 0
            for i in range(len(current_num_string)):
                digit = current_num_string[i]
                total += int(digit) ** 2

            if total in visited_nums_set:
                return False
            if total == 1:
                return True
            visited_nums_set.add(total)
            current_num_string = str(total)


m = 1
print(Solution.happy_number(m))
