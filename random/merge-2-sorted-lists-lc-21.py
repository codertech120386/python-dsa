from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:

    @staticmethod
    def insert_into_linked_list(nodes_list, linked_list):
        linked_list.head = nodes_list

    @staticmethod
    def merge_two_sorted_lists(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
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


l1, l2 = [1, 2, 4], [1, 3, 4]
nodes_list_one = create_nodes_list(l1)
nodes_list_two = create_nodes_list(l2)
print(Solution.merge_two_sorted_lists(nodes_list_one, nodes_list_two))
