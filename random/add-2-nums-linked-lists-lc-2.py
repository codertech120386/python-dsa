from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __str__(self):
        return f"val is {self.val}"


class Solution:
    @staticmethod
    def add_two_number_linked_list(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        current = dummy
        carry = 0

        while l1 or l2 or carry:
            value_1 = l1.val if l1 else 0
            value_2 = l2.val if l2 else 0

            # new digit
            total = value_1 + value_2 + carry
            carry = total // 10
            value = total % 10
            current.next = ListNode(value)

            current = current.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return dummy.next


def create_nodes_list(val_list):
    nodes_list = []

    for val in val_list:
        node = ListNode(val)
        if len(nodes_list):
            nodes_list[-1].next = node
            nodes_list.append(node)
        else:
            nodes_list.append(node)

    linked_list = nodes_list[0]

    prev, current = None, linked_list

    while current:
        next = current.next
        current.next = prev
        prev = current
        current = next

    return prev


list1, list2 = [2, 4, 3], [5, 6, 4]
l1_list = create_nodes_list(list1)
l2_list = create_nodes_list(list2)
print(Solution.add_two_number_linked_list(l1_list, l2_list))
