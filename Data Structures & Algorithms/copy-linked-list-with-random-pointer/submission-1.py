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
        copy_hash={}
        old=head
        while old:
            clone=Node(old.val)
            copy_hash[old]=clone
            old=old.next
        old=head
        while old:
            clone=copy_hash[old]
            clone.next=copy_hash[old.next] if old.next else None
            clone.random=copy_hash[old.random] if old.random else None
            old=old.next
        clone_head=copy_hash[head]
        return clone_head