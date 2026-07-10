class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) >= 3:
            import itertools
            out = set()
            comb_idxs = list(itertools.combinations(range(len(nums)), 3))
            for comb in comb_idxs:
                i,j,k = comb
                if (nums[i] + nums[j] + nums[k]) == 0:
                    vals = sorted([nums[i], nums[j], nums[k]])
                    out.add((vals[0], vals[1], vals[2]))
            
            final_out = []
            for val in out:
                final_out.append(list(val))

            return final_out
        else:
            return []