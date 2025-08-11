class Solution(object):
    @staticmethod
    def group_anagrams(strs):
        anagrams_hash = {}

        for word in strs:
            word = word
            sorted_word = "".join(sorted(word))
            if sorted_word in anagrams_hash:
                anagrams_hash[sorted_word].append(word)
            else:
                anagrams_hash[sorted_word] = [word]

        output = []

        for ord_str in anagrams_hash:
            output.append(anagrams_hash[ord_str])

        return output


# nums = [2, 7, 11, 15]
# target = 9
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
# strs = [""]
# strs = ["a"]
# strs = ["bdddddddddd", "bbbbbbbbbbc"]

print(Solution.group_anagrams(strs))
