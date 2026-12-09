class LRUCache(object):

    class Node:
        def __init__(self, key, value):
            self.key = key
            self.value = value
            self.prev = None
            self.next = None

    def __init__(self, capacity):
        """
        :type capacity: int
        """
        self.capacity = capacity
        self.cache = {}

        # Dummy head and tail
        self.head = self.Node(0, 0)
        self.tail = self.Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        """Remove node from linked list."""
        node.prev.next = node.next
        node.next.prev = node.prev

    def add_to_end(self, node):
        """Add node just before tail (most recently used)."""
        node.prev = self.tail.prev
        node.next = self.tail

        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key):
        """
        :type key: int
        :rtype: int
        """
        if key not in self.cache:
            return -1

        node = self.cache[key]

        # Move to most recently used position
        self.remove(node)
        self.add_to_end(node)

        return node.value

    def put(self, key, value):
        """
        :type key: int
        :type value: int
        :rtype: None
        """
        # Key already exists
        if key in self.cache:
            node = self.cache[key]
            node.value = value

            # Move to most recently used
            self.remove(node)
            self.add_to_end(node)

            return

        # Create new node
        node = self.Node(key, value)
        self.cache[key] = node
        self.add_to_end(node)

        # Capacity exceeded
        if len(self.cache) > self.capacity:
            lru = self.head.next

            self.remove(lru)
            del self.cache[lru.key]
