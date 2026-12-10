# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        expon1,expon2,exponres=0,0,1
        trav1,trav2=l1,l2
        num1,num2=0,0
        result=ListNode()
        while trav1:
            num1+=(trav1.val*(10**expon1))
            expon1+=1
            trav1=trav1.next
        # print(num1)
        while trav2:
            num2+=(trav2.val*(10**expon2))
            expon2+=1
            trav2=trav2.next
        res=num1+num2
        if res==0:
            return ListNode(res)
        # print(res)
        travresult=result
        while res>0:
            val_add=res%10
            # print(res,val_add)
            travresult.next=ListNode(val_add)
            travresult=travresult.next
            res-=val_add
            res=res//10
        # while result:
        #     print(result.val)
        #     result=result.next
        return result.next

