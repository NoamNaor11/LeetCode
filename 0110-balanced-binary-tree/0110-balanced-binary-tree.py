# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        # Calling an helper function and saving its answer
        root_ans = self.recurse(root)
        # final check
        if root_ans[1] == False:
            return False
        else:
            return True



    def recurse(self, root: TreeNode | None) -> tuple[int, bool]:
        if root == None:
            return (0, True)

        # Saving answer of each son (heigth of node, bool val of node)
        left_h, left_bool = self.recurse(root.left)
        right_h, right_bool = self.recurse(root.right)
        
        # getting the current height by taking the max of each son and adding +1 of the node itself
        current_height = max(left_h, right_h) + 1

        # getting the current node final boolean val, true only if both his sons are True and the main condition applies
        current_bool = left_bool and right_bool and abs(left_h - right_h) < 2

        # Returning the tuple
        return current_height, current_bool
        

