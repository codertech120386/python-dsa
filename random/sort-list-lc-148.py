from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    @staticmethod
    def get_middle(head):
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    @staticmethod
    def merge(list_one, list_two):
        # create a dummy and tail which is Null

        tail = dummy = ListNode()
        while list_one and list_two:
            if list_one.val <= list_two.val:
                tail.next = list_one
                list_one = list_one.next
            else:
                tail.next = list_two
                list_two = list_two.next
            tail = tail.next
        # if elements are pending after merge is over then add them to the tail
        if list_one is not None:
            tail.next = list_one
        if list_two is not None:
            tail.next = list_two

        return dummy.next

    @staticmethod
    def sort_list(head: Optional[ListNode]) -> Optional[ListNode]:
        # if head is not present or head.next is not present then return None
        if not head or not head.next:
            return head

        # get the middle assign left to head and right to middle
        middle = Solution.get_middle(head)

        left = head
        right = middle
        tmp = right.next
        right.next = None
        right = tmp

        # split the list into 2 halves and assign the left half to left and right half to right
        # recursively spilt the list till we have just one node remaining
        left = Solution.sort_list(left)
        right = Solution.sort_list(right)

        # merge the lists
        result = Solution.merge(left, right)
        return result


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


n = [4, 2, 1, 3]
nodes_list = create_nodes_list(n)
print(Solution.sort_list(nodes_list))
