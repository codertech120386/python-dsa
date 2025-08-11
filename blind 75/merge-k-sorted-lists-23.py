from typing import Optional, List

from linked_list import ListNode, create_nodes_list


class Solution:
    def merge_lists(self, l1, l2):
        dummy = ListNode()
        tail = dummy

        while l1 and l2:
            if l1.val < l2.val:
                tail = l1.next
                l1.next = l1
            else:
                tail = l2.next
                l2.next = l2
            tail = tail.next

        if l1:
            tail.next = l1
        if l2:
            tail.next = l2

        return dummy.next

    def merge_k_sorted_lists(
        self, lists: List[Optional[ListNode]]
    ) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None

        while len(lists) > 1:
            merged_lists = []

            for i in range(0, len(lists), 2):
                list_1 = lists[i]
                list_2 = lists[i + 1] if (i + 1) < len(lists) else None
                merged_lists.append(self.merge_lists(list_1, list_2))
            lists = merged_lists
            return lists[0]


lists_array = [[1, 4, 5], [1, 3, 4], [2, 6]]
l_lists = []

for list in lists_array:
    list_array = create_nodes_list(list)
    l_lists += list_array

solution = Solution()
print(solution.merge_k_sorted_lists(l_lists))
