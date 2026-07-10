class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not len(edges) == n-1:
            return False
        root = {}
        for i in range(n):
            root[i] = i
        
        def find_root(v):
            if root[v] == v:
                return root[v]
            else:
                root[v] = find_root(root[v])
                return root[v]
            
        for a, b in edges:
            root1, root2 = find_root(a), find_root(b)
            if root1 == root2:
                return False
            root[root2] = root1
            
        for i in range(n):
            find_root(i)

        return len(set(root.values())) == 1
