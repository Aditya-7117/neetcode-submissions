class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, curComb, total):
            if total == target:
                res.append(curComb.copy())
                return
            if i >= len(nums) or total > target:
                return

            curComb.append(nums[i])        
            dfs(i, curComb, total + nums[i])
            curComb.pop()
            dfs(i + 1, curComb, total)
        dfs(0, [], 0)
        return res        