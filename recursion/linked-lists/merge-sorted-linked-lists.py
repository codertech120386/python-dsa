from reverse import LinkedList


def merge_sorted_linked_list(node_1, node_2):
    if not node_1:
        if node_2:
            merge_sorted_linked_list(None, node_2.next)
            print(node_2.val)
        return node_2
    if not node_2:
        if node_1:
            merge_sorted_linked_list(node_1.next, None)
            print(node_1.val)
        return node_1

    if node_1.val < node_2.val:
        node_1.next = merge_sorted_linked_list(node_1.next, node_2)
        print(node_1.val)
        return node_1
    else:
        node_2.next = merge_sorted_linked_list(node_1, node_2.next)
        print(node_2.val)
        return node_2


linked_list1 = LinkedList()
linked_list1.append(1)
linked_list1.append(8)
linked_list1.append(22)
linked_list1.append(40)

linked_list2 = LinkedList()
linked_list2.append(4)
linked_list2.append(11)
linked_list2.append(16)
linked_list2.append(20)

merge_sorted_linked_list(linked_list1.head, linked_list2.head)
