# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if not subRoot:
            return True
        if not root:
            return False
        val = self.recurse(root, subRoot)
        if val == False:
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        else:
            return True

    def recurse(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if (not (p) and not (q)):
            return True
        if (p and not q) or (not p and q) or (p.val - q.val != 0):
            return False

        right = self.recurse(p.right, q.right)
        left = self.recurse(p.left, q.left)

        return right and left