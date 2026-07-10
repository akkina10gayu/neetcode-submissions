class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not edges:
            if n <= 1:
                return True
            else:
                return False
        if len(edges)+1 != n:
            return False
        root = {}
        for a, b in edges:
            root[a] = a
            root[b] = b
        
        def find_root(v):
            if root[v] == v:
                return root[v]
            else:
                root[v] = find_root(root[v])
                return root[v]
        
        for a,b in edges:
            root1, root2 = find_root(a), find_root(b)
            if root1 == root2:
                return False
            root[root2] = root1
        
        return len(set(root.values()))==1
        