class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)!=n-1:
            return False
        root = [i for i in range(n+1)]

        def find_root(v):
            if v == root[v]:
                return root[v]
            else:
                root[v] = find_root(root[v])
                return root[v]
        
        for edge in edges:
            root1, root2 = find_root(edge[0]), find_root(edge[1])
            if root1 == root2:
                return False
            root[root2] = root1
        
        if len(set(root))==2:
            return True
        return False