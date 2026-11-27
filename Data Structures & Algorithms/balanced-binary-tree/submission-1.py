# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def height(node):
            if node is None:
                return 0
            left_height = height(node.left)
            right_height = height(node.right)
            if left_height == -1 or right_height == -1:
                return -1
            if abs(left_height - right_height) > 1:
                return -1 
            return max(left_height, right_height) + 1
        return height(root) != -1

        # Time: O(n) -- visit each node once and do O(1) work per node
        # Space: O(h) -- where h is height of tree. recursion stack grows with the tree height h. O(n) in worst case (a skewed tree), O(log n) for a balanced tree