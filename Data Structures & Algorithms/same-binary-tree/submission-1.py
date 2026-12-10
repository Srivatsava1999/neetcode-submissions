# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if p and q and p.val==q.val:
            return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)
        else:
            return False
        # stack=[]
        # def dfs(root,s):
        #     nonlocal stack
        #     if not root:
        #         return [True,stack]
        #     left=dfs(root.left,'l')
        #     right=dfs(root.right,'r')
        #     re_val=str(root.val)+s
        #     if stack and  re_val==stack[0]:
        #         stack.pop(0)
        #         return stack
        #     return stack.append(re_val)
        # return not stack
            