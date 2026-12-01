class Node:
    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val
        self.prev: Optional[Node] = None
        self.next: Optional[Node] = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hmap = {}
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node) -> None:
        prev_node = node.prev
        next_node = node.next
        if prev_node and next_node:
            prev_node.next = next_node
            next_node.prev = prev_node

    def _add_to_mru(self, node: Node) -> None:
        prev_mru = self.tail.prev
        node.prev = prev_mru
        node.next = self.tail
        if prev_mru:
            prev_mru.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.hmap:
            return -1
        node = self.hmap[key]
        self._remove(node)
        self._add_to_mru(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.hmap:
            node = self.hmap[key]
            node.val = value
            self._remove(node)
            self._add_to_mru(node)
            return

        if len(self.hmap) >= self.capacity:
            lru = self.head.next
            if lru and lru is not self.tail:
                self._remove(lru)
                del self.hmap[lru.key]

        node = Node(key, value)
        self.hmap[key] = node
        self._add_to_mru(node)