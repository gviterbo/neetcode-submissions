class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.ans = nums
        self.k = k
        heapq.heapify(self.ans)
        while len(self.ans) > k:
            heapq.heappop(self.ans)

    def add(self, val: int) -> int:
        heapq.heappush(self.ans, val)
        if len(self.ans) > self.k:
            heapq.heappop(self.ans)
        
        return self.ans[0]
