class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if len(piles) == h:
            return max(piles)
        
        l = 1
        r = max(piles)
        while l<=r:
            mid = (l+r)//2
            hours = 0
            for pile in piles:
                hours += pile//mid
                if pile % mid > 0:
                    hours += 1
            if hours <= h:
                r = mid - 1
            else:
                l = mid + 1
        return l
