# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        curr = root
        while curr:
            if curr.left:
                # Find the rightmost node in the left subtree
                rightmost = curr.left
                while rightmost.right:
                    rightmost = rightmost.right

                # Connect original right subtree to the rightmost node of left subtree
                rightmost.right = curr.right

                # Move left subtree to the right and clear left child
                curr.right = curr.left
                curr.left = None

            curr = curr.right