from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __str__(self):
        return f"val is {self.val}"


class Solution:
    @staticmethod
    def reverse_linked_lists(head: Optional[ListNode]) -> Optional[ListNode]:
        # 1 -> 2 -> 3 -> 4 -> 5
        prev, current = None, head

        while current:
            next = current.next
            current.next = prev
            prev = current
            current = next

        return prev


def create_nodes_list(val_list):
    nodes_list = []

    for val in val_list:
        node = ListNode(val)
        if len(nodes_list):
            nodes_list[-1].next = node
            nodes_list.append(node)
        else:
            nodes_list.append(node)

    return nodes_list[0]


h = [1, 2, 3, 4, 5]
h_list = create_nodes_list(h)
print(Solution.reverse_linked_lists(h_list))
