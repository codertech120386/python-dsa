from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __str__(self):
        return f"val is {self.val}"


class Solution:
    @staticmethod
    def remove_linked_list_elements(
        head: Optional[ListNode], val: int
    ) -> Optional[ListNode]:
        dummy = ListNode(next=head)
        prev, current = dummy, head

        while current:
            next = current.next
            if current.val == val:
                prev.next = next
                current = next
            else:
                prev = current
                current = next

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

    return nodes_list[0]


h, value = [1, 2, 6, 3, 4, 5, 6], 6
h_list = create_nodes_list(h)
print(Solution.remove_linked_list_elements(h_list, value))
