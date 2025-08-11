class Node:
    def __init__(self, key, value):
        self.key, self.value = key, value
        self.prev, self.next = None, None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left

    # remove from left
    def remove(self, node):
        node.prev.next, node.next.prev = node.next, node.prev
        del self.cache[node.key]

    # insert to right
    def insert(self, node):
        self.right.prev.next, node.next = node, self.right
        self.right.prev, node.prev = node, self.right.prev
        self.cache[node.key] = node

    def get(self, key: int) -> int:
        if key in self.cache:
            # remove this node
            node = Node(key, self.cache[key].value)
            self.remove(self.cache[key])

            # insert it back
            self.insert(node)

            return self.cache[key].value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])

        if self.capacity == len(self.cache):
            self.remove(self.left.next)
        node = Node(key, value)
        self.insert(node)


lRUCache = LRUCache(2)
lRUCache.put(1, 1)  # cache is {1=1}
lRUCache.put(2, 2)  # cache is {1=1, 2=2}
print(lRUCache.get(1))  # return 1
lRUCache.put(3, 3)  # LRU key was 2, evicts key 2, cache is {1=1, 3=3}
print(lRUCache.get(2))  # returns -1 (not found)
lRUCache.put(4, 4)  # LRU key was 1, evicts key 1, cache is {4=4, 3=3}
print(lRUCache.get(1))  # return -1 (not found)
print(lRUCache.get(3))  # return 3
print(lRUCache.get(4))  # return 4
