import heapq
from typing import List


class Solution:
    @staticmethod
    def hand_of_straights(hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        cards_count_dict = {}
        for card in hand:
            cards_count_dict[card] = 1 + cards_count_dict.get(card, 0)

        min_heap = list(cards_count_dict.keys())
        heapq.heapify(min_heap)

        while min_heap:
            first = min_heap[0]

            for i in range(first, first + groupSize):
                if i not in cards_count_dict:
                    return False

                cards_count_dict[i] -= 1
                if cards_count_dict[i] == 0:
                    if i != min_heap[0]:
                        return False
                    heapq.heappop(min_heap)

        return True


# p = [2, 1, 3, 6, 2, 3, 4, 8, 9]
# g = 3
p = [2, 2, 3, 3, 4, 4]
g = 2
print(Solution.hand_of_straights(p, g))
