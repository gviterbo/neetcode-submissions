class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        l = []
        for a,b in points:
            l.append([a*a+b*b, [a,b]])
        heapq.heapify(l)
        
        ans = []
        for i in range(k):
            ans.append(heapq.heappop(l)[1])
        return ans