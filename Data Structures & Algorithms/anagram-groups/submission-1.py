class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_dict = {}
        for s in strs:
            s_sorted = ''.join(sorted(s))
            if s_sorted not in ana_dict:
                ana_dict[s_sorted] = [s]
            else:
                ana_dict[s_sorted] += [s]
        
        out = []
        for k in ana_dict:
            out.append(ana_dict[k])
        return out