class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        used = set()

        def dfs():
            if len(path) == len(nums):
                res.append(path.copy())
                return
            
            for n in nums:
                if n not in used:
                    used.add(n)
                    path.append(n)
                    dfs()

                    path.pop()
                    used.remove(n)
        dfs()
        return res
        