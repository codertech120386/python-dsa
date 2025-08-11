from typing import Optional

from linked_list import ListNode, create_nodes_list


class Solution:
    @staticmethod
    def linked_list_cycle(head: Optional[ListNode]) -> bool:
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False


h = [1, 2]
h_list = create_nodes_list(h)
print(Solution.linked_list_cycle(h_list))
