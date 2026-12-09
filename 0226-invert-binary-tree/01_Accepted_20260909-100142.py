# Definition for a binary tree node.
# class TreeNode(object):
class Solution(object):
    def invertTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: Optional[TreeNode]
        """
        if root is None:
            return None

        # Swap left and right
        root.left, root.right = root.right, root.left

        # Invert both subtrees
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root
