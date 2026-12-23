# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        
        # return : [withRoot, WithoutRoot]
        def dfs(root):
            if not root:
                return [0, 0]
            
            leftPair = dfs(root.left)
            rightPair = dfs(root.right)

            # With root: root is selected
                # - we have to sleect withoutRoot for left child and right child
            withRoot = root.val + leftPair[1] + rightPair[1]

            # Without root: root is not selected
                # - then we don't have any restriction on left/right child : Select or not select
                # - hence take max of both withRoor and WithoutRoot values
            withoutRoot = max(leftPair) + max(rightPair)

            return [withRoot, withoutRoot]
        
        withR, withoutR = dfs(root)
        return max(withR, withoutR)
        