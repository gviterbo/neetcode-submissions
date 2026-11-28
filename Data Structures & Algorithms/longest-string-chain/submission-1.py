class Solution:
    def longestStrChain(self, words: List[str]) -> int:
        v = [(len(w), w) for w in words]
        v.sort()
        d = {}
        for l, w in v:
            d[w] = 1
        best = 1
        for l, w in v: 
            for i in range(len(w)):
                s = w[:i]+w[i+1:]
                if s in d.keys():
                    d[w] = max(d[w], d[s]+1)
                    best = max(d[w], best)
        return best