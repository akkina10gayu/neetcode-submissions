class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_dict = {}
        for string in strs:
            str_sorted = ''.join(sorted(list(string)))
            if str_sorted in ana_dict:
                anas = ana_dict[str_sorted]
                ana_dict[str_sorted] = anas + [string]
            else:
                ana_dict[str_sorted] = [string]

        out = []
        for key in ana_dict:
            vals = ana_dict[key]
            out.append(vals)

        return out