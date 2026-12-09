class Solution(object):
    def isSameTree(self, p, q):
        """
        :type p: Optional[TreeNode]
        :type q: Optional[TreeNode]
        :rtype: bool
        """
        # Both nodes are None
        if p is None and q is None:
            return True

        # One is None or values are different
        if p is None or q is None or p.val != q.val:
            return False

        # Compare left and right subtrees
        return (self.isSameTree(p.left, q.left) and
                self.isSameTree(p.right, q.right))

        