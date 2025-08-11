from builtins import str
from typing import List


class Solution:
    @staticmethod
    def word_break(s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[len(s)] = True

        for i in range(len(s) - 1, -1, -1):
            for word in wordDict:
                if (i + len(word)) <= len(s) and s[i : i + len(word)] == word:
                    dp[i] = dp[i + len(word)]
                    if dp[i]:
                        break
        return dp[0]


string = "catsanddog"
wDict = ["cats", "dog", "sand", "and", "cat"]
print(Solution.word_break(string, wDict))
