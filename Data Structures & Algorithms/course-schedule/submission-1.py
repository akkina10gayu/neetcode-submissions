class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visited = []
        courses_sorted = []
        cycle = set()
        is_cycle = False

        prereq_dict = {}
        for c1, c2 in prerequisites:
            if c1 in prereq_dict:
                prereq_dict[c1] += [c2]
            else:
                prereq_dict[c1] = [c2]

        def dfs(cor):
            nonlocal is_cycle
            if cor in cycle:
                is_cycle = True
                return
            cycle.add(cor)
            if cor in prereq_dict:
                for pre_cor in prereq_dict[cor]:
                    if pre_cor not in visited:
                        dfs(pre_cor)
            cycle.remove(cor)
            visited.append(cor)
            courses_sorted.append(cor)

        for cor in range(numCourses):
            if cor not in visited:
                dfs(cor)
                if is_cycle:
                    return False

        return len(courses_sorted)==numCourses