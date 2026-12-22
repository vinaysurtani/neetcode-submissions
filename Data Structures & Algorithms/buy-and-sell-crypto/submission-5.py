class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        l, r = 0, 1 #set L and R
        while r < len(prices):
            if prices[l] < prices[r]: #ideal case, we want this to get max diff
                diff = prices[r] - prices[l]
                maxP = max(maxP, diff) # only update if more than last max profit
            else: # case when l > r
                l = r # we do this to set the lowest val on left
            r += 1 #this happens by default AND OUTSIDE the else loop
        return maxP
            