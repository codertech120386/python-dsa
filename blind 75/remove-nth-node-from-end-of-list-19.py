from typing import Optional

from linked_list import create_nodes_list


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    @staticmethod
    def remove_nth_node_from_end_of_list(
        head: Optional[ListNode], n: int
    ) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        left = dummy
        right = head

        i = 0
        while i < n:
            right = right.next
            i += 1

        while right:
            left = left.next
            right = right.next

        left.next = left.next.next

        return dummy.next


h = [1, 2, 3, 4, 5]
num = 2
h_list = create_nodes_list(h)
print(Solution.remove_nth_node_from_end_of_list(h_list, num))
