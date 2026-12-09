class Solution(object):
    def findRedundantConnection(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: List[int]
        """

        n = len(edges)

        # Parent array
        parent = [i for i in range(n + 1)]

        # Find the root of a node
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Process every edge
        for u, v in edges:
            root_u = find(u)
            root_v = find(v)

            # If both have the same root, a cycle is formed
            if root_u == root_v:
                return [u, v]

            # Connect the two components
            parent[root_u] = root_v

        return []