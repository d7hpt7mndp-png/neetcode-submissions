# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
"""
A path can’t fork, so a node can play one of two roles in a path:

The peak of an arch: the path comes up from the left child, through the node, and down the right child. It uses both sides, but it can’t continue up to the parent.
A link in a chain: the path comes up from one child, through the node, and on to the parent. It can only use one side.
"""
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = [root.val]

        # return max path sum without split
        def dfs(root):
            if not root:
                return 0

            leftMax = dfs(root.left)
            rightMax = dfs(root.right)
            leftMax = max(leftMax, 0)
            rightMax = max(rightMax, 0)

            # compute max path sum WITH split
            # arch: both sides, candidate answer
            res[0] = max(res[0], root.val + leftMax + rightMax)

            # chain: one side, handed to the parent
            return root.val + max(leftMax, rightMax)

        dfs(root) # run the traversal; its return value is deliberately ignored
        return res[0] # the answer is the best arch seen anywhere


