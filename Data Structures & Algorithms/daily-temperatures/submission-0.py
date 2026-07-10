class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        out = []

        for i in range(len(temperatures)-1):
            j = i+1
            out_day = 0
            if max(temperatures[j:]) > temperatures[i]:
                while j < len(temperatures):
                    if temperatures[j]>temperatures[i]:
                        out_day = j-i
                        break
                    else:
                        j += 1
                
            out.append(out_day)
        
        out.append(0)
        return out