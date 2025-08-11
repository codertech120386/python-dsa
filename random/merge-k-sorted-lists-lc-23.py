from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    @staticmethod
    def merge_k_sorted_lists(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # hard problem so not done for now but the solution is to merge the lists till we
        # have one list and then return it
        pass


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
print(Solution.merge_k_sorted_lists(nodes_list_one, nodes_list_two))
