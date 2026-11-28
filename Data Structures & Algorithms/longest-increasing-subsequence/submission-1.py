class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        seq = [1 for _ in range(len(nums))]
        for i in range(1,len(nums)):
            m = 0
            for j in range(i-1,-1, -1):
                if nums[j] < nums[i]:
                    seq[i] = seq[j] + 1
                elif nums[j] == nums[i]:
                    seq[i] = seq[j]
                m = max(seq[i], m)
            seq[i] = m
        print(seq)
        return max(seq)
