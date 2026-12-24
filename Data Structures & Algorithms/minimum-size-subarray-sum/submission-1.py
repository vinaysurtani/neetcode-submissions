class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        subLen = float('inf')
        l = 0
        subsum = 0
        for r in range(len(nums)):
            subsum += nums[r]
            if subsum >= target:
                subLen =  min(subLen, r - l + 1)
                #print(f'first sublen is {subLen}')
                while subsum >= target:
                    #print(f'inside sublen update start')
                    subLen = min(subLen, r - l + 1)
                    #print(f'updated sublen is {subLen}')
                    subsum -= nums[l]
                    l += 1
        return subLen if subLen != float('inf') else 0



#running two points, l and r
# r moves when sum of nums in window < target
# when sum > target, update length of window
# we want min len, so update line could be subLen = min(subLen, r - l + 1)
# now, after the update, we will move left pointer till we still have sum > target
# so a while loop there, like first subtract nums[l] from sum, then while sum > target
# if we fall under the condition, then move r