class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        v = [0 for _ in range(amount+1)]

        for i in range(1,amount+1):
            v[i] = amount + 1
            for c in coins:
                if c > i: continue
                if v[i-c] == -1: continue
                v[i] = min(v[i-c] + 1, v[i])
            if v[i] == amount+1:
                v[i] = -1
        return v[amount]