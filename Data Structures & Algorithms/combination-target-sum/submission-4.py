class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, cur, total): # Index, current combination, running sum
            # Success: target sum achieved
            if total == target:
                res.append(cur.copy())
                return
            # Reject: no numbers left or target exceeded
            if i >= len(nums) or total > target:
                return

            # INCLUDE: stay at i because repetition is allowed
            cur.append(nums[i])
            dfs(i, cur, total + nums[i])

            # EXCLUDE: undo the choice and explore the next number
            cur.pop()
            dfs(i + 1, cur, total)

        dfs(0, [], 0)
        return res