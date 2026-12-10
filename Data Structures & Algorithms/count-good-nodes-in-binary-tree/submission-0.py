# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        return self.helper(root,root.val)
    def helper(self,node: TreeNode,maxval: int) -> int:
        if not node:
            return 0
        res=1 if node.val>=maxval else 0
        maxval=max(maxval,node.val)
        res+=self.helper(node.left,maxval)
        res+=self.helper(node.right,maxval)
        return res
        