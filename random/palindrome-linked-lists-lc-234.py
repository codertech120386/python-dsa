from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __str__(self):
        return f"val is {self.val}"


class Solution:
    @staticmethod
    def palindrome_linked_lists(head: Optional[ListNode]) -> bool:
        #### array solution ####
        # nums = []
        #
        # while head:
        #     nums.append(head.val)
        #     head = head.next
        #
        # left, right = 0, len(nums) - 1
        #
        # while left <= right:
        #     if nums[left] != nums[right]:
        #         return False
        #
        #     left += 1
        #     right -= 1
        #
        # return True

        fast, slow = head, head

        # find the middle
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        # reverse the second portion of the linked list
        prev = None

        while slow:
            tmp = slow.next
            slow.next = prev
            prev = slow
            slow = tmp

        # check if palindrome
        left, right = head, prev

        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next

        return True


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


h = [1, 2, 2, 4]
h_list = create_nodes_list(h)
print(Solution.palindrome_linked_lists(h_list))
