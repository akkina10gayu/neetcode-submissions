"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        adj_list = {}
        from collections import deque
        q = deque()

        q.append(node)
        visited = {}

        while q:
            n = q.popleft()
            val = n.val
            if not val in visited:
                new_node = Node(val)
                visited[val] = new_node
                neighs = n.neighbors
                q.extend(neighs)
                for nei in neighs:
                    if val in adj_list:
                        adj_list[val] += [nei.val]
                    else:
                        adj_list[val] = [nei.val]
        
        new_node = visited[node.val]
        for key in adj_list:
            x_node = visited[key]
            for neig in adj_list[key]:
                x_node.neighbors.append(visited[neig])

        return new_node