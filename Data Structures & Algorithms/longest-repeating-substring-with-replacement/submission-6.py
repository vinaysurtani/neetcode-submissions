class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int) # holds counts of chars
        res = 0
        l = 0
        for r in range(len(s)):
            count[s[r]] += 1
            while (r - l + 1) - max(count.values()) > k: # checks for cases to decide when to move the left pointer, or reduce the window from left, its in while so that we can repeatedly do that till its completed
                count[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1) #pick the max val
        return res