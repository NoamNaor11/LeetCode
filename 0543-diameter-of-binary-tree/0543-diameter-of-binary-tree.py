# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        height, diam = self.recurse(root)
        return diam
        
    def recurse(self, root: Optional[TreeNode]) -> tuple[int, int]:
        if root == None:
            return (0, 0)
        left_h, left_d = self.recurse(root.left)
        right_h, right_d = self.recurse(root.right)

        current_h = max(left_h, right_h) + 1
        current_d = max(left_h + right_h, left_d, right_d)
        
        return (current_h, current_d)