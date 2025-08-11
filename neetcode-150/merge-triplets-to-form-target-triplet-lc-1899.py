from typing import List


class Solution:
    @staticmethod
    def merge_triplets_to_form_target_triplet(
        triplets: List[List[int]], target: List[int]
    ) -> bool:
        good = set()
        for t in triplets:
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue

            for i, v in enumerate(t):
                if v == target[i]:
                    good.add(i)
                    if len(good) == 3:
                        return True

        return False


# p = [[2, 5, 3], [1, 8, 4], [1, 7, 5]]
# t = [2, 7, 5]
p = [[3, 4, 5], [4, 5, 6]]
t = [3, 2, 5]
print(Solution.merge_triplets_to_form_target_triplet(p, t))
