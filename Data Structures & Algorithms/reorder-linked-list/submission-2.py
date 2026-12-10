# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head or head.next:
            
            slow,fast=head,head
            while fast and fast.next:
                slow=slow.next
                fast=fast.next.next
            if slow.next:
                
                sec_half=slow.next
                slow.next=None
                prev=None
                while sec_half:
                    temp=sec_half.next
                    sec_half.next=prev
                    prev=sec_half
                    sec_half=temp
                traverse=prev
                while traverse:
                    print(traverse.val)
                    traverse=traverse.next
                print(prev.val,head.val)
                newhead=head
                newreverse=prev
                while newreverse:
                    temph=newhead.next 
                    tempr=newreverse.next if newreverse.next else None
                    newhead.next=newreverse
                    newreverse.next=temph
                    newhead=temph
                    newreverse=tempr