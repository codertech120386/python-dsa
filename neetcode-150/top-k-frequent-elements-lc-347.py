class Solution(object):
    @staticmethod
    def top_k_frequent_elements(nums, k):
        nums_count_hash = {}

        for num in nums:
            if num in nums_count_hash:
                nums_count_hash[num] += 1
            else:
                nums_count_hash[num] = 1

        counts_hash = {i: [] for i in range(1, len(nums) + 1)}

        for num in nums_count_hash:
            counts_hash[nums_count_hash[num]].append(num)

        output = []
        for i in range(len(counts_hash), -1, -1):
            if len(counts_hash[i]) > 0:
                for num in counts_hash[i]:
                    output.append(num)
                    if len(output) == k:
                        return output


nums = [1, 1, 1, 2, 2, 3]
k = 2
# nums = [1]
# k = 1

print(Solution.top_k_frequent_elements(nums, k))
