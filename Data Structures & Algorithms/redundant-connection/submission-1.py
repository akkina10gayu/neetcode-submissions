class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # Union-Find Method, updating the root of all the connected vertices, if root of both are same then return the edge
        root = [i for i in range(len(edges)+1)]

        def find_root(node):
            if root[node] != node:
                root[node] = find_root(root[node])
            return root[node]
        
        for edge in edges:
            root1, root2 = find_root(edge[0]), find_root(edge[1])
            if root1 == root2:
                return edge
            root[root2] = root1