# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow,fast=head,head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
            if slow==fast:
                return True
        return False
        
        # val_set=set()
        # traverse=head
        # while traverse.next:
        #     if traverse.val in val_set:
        #         return True
        #     val_set.add(traverse.val)
        #     traverse=traverse.next

        # return False