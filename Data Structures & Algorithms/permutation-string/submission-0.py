class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_graph = {}
        for i in range(len(s1)):
            if s1[i] in s1_graph:
                s1_graph[s1[i]] += 1
            else:
                s1_graph[s1[i]] = 1
        
        for left in range(len(s2)-len(s1)+1):
            visited = {}
            right = left
            while right<len(s2):
                if s2[right] in s1_graph:
                    if s2[right] in visited:
                        if visited[s2[right]]<s1_graph[s2[right]]:
                            visited[s2[right]] += 1
                            right += 1
                        else:
                            break
                    else:
                        visited[s2[right]] = 1
                        right += 1
                else:
                    break
            vis_sum = 0
            for k in visited:
                vis_sum += visited[k]
            if vis_sum == len(s1):
                return True
        return False