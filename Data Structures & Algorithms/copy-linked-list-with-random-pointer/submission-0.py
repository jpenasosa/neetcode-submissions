"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        store = {}

        def clone(node):
            if not node:
                return None

            id_ = hex(id(node))
            if id_ in store:
                return store[id_]

            copy = Node(node.val, clone(node.next))
            store[id_] = copy
            return copy

        # Create linked list copy without random pointer
        cloned = clone(head)

        # Iterate through original and clone, clone handles null pointers otherwise uses store
        node = cloned
        cur = head
        while cur:
            node.random = clone(cur.random)
            cur = cur.next
            node = node.next

        return cloned
