class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        seq = [1]*len(nums)
        m = 1
        for i in range(1,len(nums)):
            for j in range(i-1,-1, -1):
                if nums[j] < nums[i]:
                    seq[i] = max(seq[i], seq[j]+1)
                    m = max(seq[i], m)
        return m
