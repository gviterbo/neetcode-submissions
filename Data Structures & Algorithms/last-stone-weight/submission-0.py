class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)): stones[i] = -stones[i]
        pq = heapq.heapify(stones)

        while len(stones) > 1:
            a = heapq.heappop(stones)
            b = heapq.heappop(stones)
            a, b = -a, -b
            if a == b: continue
            heapq.heappush(stones, -(a-b))
        
        if stones: return -heapq.heappop(stones)
        return 0