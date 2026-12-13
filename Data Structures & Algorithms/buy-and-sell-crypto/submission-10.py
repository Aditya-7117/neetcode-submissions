class Solution:
    def maxProfit(self, nums: List[int]) -> int:
        profit = 0
        l = 0
        
        for r in range(len(nums)):
            if nums[r] > nums[l]:
                profit = max(profit, nums[r] - nums[l])
            else:
                l = r
        return profit