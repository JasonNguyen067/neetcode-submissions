class Node:
    def __init__(self, key, value):
        self.key = key
        self.val = value

        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}

        self.left = Node(0, 0)
        self.right = Node(0, 0)

        self.left.next = self.right
        self.right.prev = self.left

    def insert(self, node):
        previous = self.right.prev
        
        previous.next = node
        node.prev = previous
        
        node.next = self.right
        self.right.prev = node 



    def remove(self, node):
        before = node.prev
        after = node.next
        before.next = after
        after.prev = before


    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val = value
            self.remove(self.cache[key])
        else:
            self.cache[key] = Node(key, value)
        
        self.insert(self.cache[key])

        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(self.cache[lru.key]) # Removes the node itself from key of the node we got from self.left.next
            del self.cache[lru.key]
