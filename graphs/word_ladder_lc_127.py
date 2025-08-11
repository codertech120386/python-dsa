from collections import defaultdict, deque
from typing import List


class Solution:
    def ladder_length(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        neighbours = defaultdict(list)
        wordList.append(beginWord)

        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j + 1 :]
                neighbours[pattern].append(word)

        visit = {beginWord}
        q = deque([beginWord])
        result = 1

        while q:
            for i in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return result
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j + 1 :]
                    for neighbour_word in neighbours[pattern]:
                        if neighbour_word not in visit:
                            visit.add(neighbour_word)
                            q.append(neighbour_word)

            result += 1
        return 0


beginWord = "hit"
endWord = "cog"
wordList = ["hot", "dot", "dog", "lot", "log", "cog"]

s = Solution()
print(s.ladder_length(beginWord=beginWord, endWord=endWord, wordList=wordList))
