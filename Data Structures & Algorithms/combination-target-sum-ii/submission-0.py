class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        if not candidates:
            return []
        result = []
        current_combination = []
        candidates.sort()

        def backtracking(index, s):
            if s == 0:
                result.append(current_combination[:])
                return
            if index==len(candidates) or s < candidates[index]:
                return
            for i in range(index, len(candidates)):
                if i>index and candidates[i]==candidates[i-1]:
                    continue
                current_combination.append(candidates[i])
                backtracking(i+1, s-candidates[i])
                current_combination.pop()
        
        backtracking(0,target)
        return result