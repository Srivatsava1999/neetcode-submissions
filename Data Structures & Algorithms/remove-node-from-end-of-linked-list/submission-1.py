# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head.next and n>0:
            return None
        length=1
        newhead=head
        while newhead.next:
            newhead=newhead.next
            length+=1
        if length==n:
            head=head.next
            return head
        
        index=length-n
        traverse=head
        prev=head
        while index>0:
            prev=traverse
            traverse=traverse.next 
            index-=1
        print(index)
        prev.next=traverse.next
        return head
        
        