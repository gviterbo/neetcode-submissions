class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l = max(weights)
        r = sum(weights)
        best = l
 
        while(l <= r):
            k = (l+r)//2
            d, s = 0, 0
            for x in weights:
                if x + s <= k:
                    s += x
                    continue
                else:
                    s = x
                    d += 1
            if s > 0: d += 1
            if d > days: l = k+1
            else:
                best = k
                r = k-1
        
        return best


