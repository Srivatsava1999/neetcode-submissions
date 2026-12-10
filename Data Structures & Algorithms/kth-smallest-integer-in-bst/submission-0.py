# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # stack=[]
        sort_list=[]
        # stack.append(root)
        # while stack:
        #     node=stack.pop()
        #     sort_list.append(node.val)
        #     if node.right:
        #         stack.append(node.right)
        #     if node.left:
        #         stack.append(node.left)
        # return sort_list[k-1]
        def dfs(node):
            if node.left:
                dfs(node.left)
            sort_list.append(node.val)
            if node.right:
                dfs(node.right)
        dfs(root)
        return sort_list[k-1]
            
