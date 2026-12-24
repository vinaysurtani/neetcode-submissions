class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        subLen = float('inf')
        l = 0
        subsum = 0
        for r in range(len(nums)):
            subsum += nums[r]
            while subsum >= target:
                subLen = min(subLen, r - l + 1)
                subsum -= nums[l]
                l += 1
        return subLen if subLen != float('inf') else 0