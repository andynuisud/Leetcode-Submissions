class Node: 
    def __init__(self, key, value):
        self.key = key
        self.value = value 
        self.prev = None
        self.next = None

class LRUCache:

    '''
        Constructor: Create the cache with the capacity 
        Get: Check if the current key that we are searching for exists, if not return -1 
        Put: Update the value of the key. If it doesn't exist, update the key-value pair to the cache. 
        If it goes over the capacity, we want to remove the least recently used key. 

        If we ever call the cache, that means that we want to update it to make it recently used. 
        Get and put want to run in o(1); -> Hashmap (O(1) Lookup time), 

        Case 1: Capacity of 3
        [(1=10), (2=20)]

        Get (2=20)
        Print (2=20, 1=10)
        Put (3=30)
        Print(3=30, 2=20, 1=10)
        Put (4=40) -> Eject 1=10, since its the least recntly used (Swap the nodes together)
        Print(4=40, 3=30, 2=20) <- 2=20, would be the next thing to eject

        Using the head and tail nodes, would allow this to be O(1) operation time complexity
    '''

    def __init__(self, capacity: int): #init cache here 
        self.capacity = capacity
        self.cache = {}

        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail  
        self.tail.prev = self.tail 

    def remove(self, node):
        previousNode = node.prev
        nextNode = node.next 
        previousNode.next = nextNode 
        nextNode.prev = previousNode

    def insert(self, node):
        currentRecentNode = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = currentRecentNode 
        currentRecentNode.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache: 
            return -1 

        node = self.cache[key]
        self.remove(node)
        self.insert(node)

        return node.value 

    def put(self, key: int, value: int) -> None:
        if key in self.cache: 
            self.remove(self.cache[key])

        node = Node(key, value)
        self.cache[key] = node 
        self.insert(node)
        
        if len(self.cache) > self.capacity: 
            lru = self.tail.prev 
            self.remove(lru)
            del self.cache[lru.key]