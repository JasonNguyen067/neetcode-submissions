# Cache you store the key linking to the node associated with that key
# If the key exist then you update the value of that node

# Insert and remove serves to update the internal node linkage structure
# Remove always removes the leftmost node newest inserts are at the right because LRU 

class Node:
    def __init__(self, key, val): 
        self.key = key
        self.val = val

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
        before = self.right.prev
        
        before.next = node
        node.prev = before
        
        node.next = self.right
        self.right.prev = node

    # Cases where we delete, get so we delete the current node
    # remove LRU for exceeding capacity

    def remove(self, node):
        prevNode = node.prev
        nextNode = node.next

        prevNode.next = nextNode
        nextNode.prev = prevNode

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
    
        self.cache[key] = Node(key, value) # overwrites or adds both for the overrwrite case or doesnt exist
        self.insert(self.cache[key])

        if len(self.cache) > self.cap:
            lru = self.left.next

            self.remove(lru) # does me deleting it from the ll remove it from the cache before?
            del self.cache[lru.key] # get the key from the lru to del 

        
