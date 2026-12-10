# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        # Getting the final value with an helper function
        val = self.recurse(p, q)
        if val == False:
            return False
        else:
            return True

        
    def recurse(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        # Stop if both are None
        if not(p) and not(q):
            return True

        # If we have a difference in structure or in value, return False
        if ((p and not q) or (q and not p)) or (p.val - q.val) != 0:
            return False

        # Same structure, same value. Getting the sons final val
        left = self.recurse(p.right, q.right)
        right = self.recurse(p.left, q.left)

        # Boolean 'and', will return True only if both of them are 'True'.
        return  right and left
