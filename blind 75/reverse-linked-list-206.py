from typing import Optional

from linked_list import ListNode, create_nodes_list


class Solution:
    @staticmethod
    def reverse_linked_list(head: Optional[ListNode]) -> Optional[ListNode]:
        prev, current = None, head

        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt

        return prev


h = [1, 2]
h_list = create_nodes_list(h)
print(Solution.reverse_linked_list(h_list))
