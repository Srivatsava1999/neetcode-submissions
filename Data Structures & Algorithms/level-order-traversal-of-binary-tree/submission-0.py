# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import collections,copy
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        result=[]
        level_list=[]
        queue=collections.deque()
        queue.append(root)
        # level_list.append(queue[0].val)
        # result.append(level_list)
        curr_node=queue[-1]
        while queue:
            node=queue.popleft()
            level_list.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
            if curr_node not in queue:
                if queue:
                    curr_node=queue[-1]
                temp=copy.deepcopy(level_list)
                result.append(temp)
                level_list.clear()
            
            
        return result
        