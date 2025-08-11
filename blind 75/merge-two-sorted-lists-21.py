from typing import Optional

from linked_list import ListNode, create_nodes_list


class Solution:
    @staticmethod
    def merge_two_sorted_lists(
        list1: Optional[ListNode], list2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy

        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        if list1:
            tail.next = list1

        if list2:
            tail.next = list2

        return dummy.next


l1 = [1, 2, 4]
l2 = [1, 3, 4]
l1_list = create_nodes_list(l1)
l2_list = create_nodes_list(l2)
print(Solution.merge_two_sorted_lists(l1_list, l2_list))
