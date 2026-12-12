# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists)==0:
            return None
        res=ListNode(0)
        cur=res
        minheap=[]
        for i,lst in enumerate(lists):
            if lst is not None:
                heapq.heappush(minheap,(lst.val,i,lst))
        while minheap:
            val,i,popped=heapq.heappop(minheap)
            cur.next=popped
            cur=cur.next
            if popped.next:
                node=popped.next
                heapq.heappush(minheap,(node.val,i,node))
        return res.next
        