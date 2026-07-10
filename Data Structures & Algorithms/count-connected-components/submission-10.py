class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        root = {}
        for i in range(n):
            root[i] = i
        
        def find_root(v):
            if root[v] != v:
                root[v] = find_root(root[v])
            return root[v]
        
        for a,b in edges:
            root1, root2 = find_root(a), find_root(b)
            root[root2] = root1
        
        for i in range(n):
            find_root(i)
        return len(set(root.values()))