class Solution:                         # O(n! * n)
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        used = set()

        def dfs():
            # A complete permutation has been formed
            if len(path) == len(nums):
                res.append(path.copy())
                return

            for n in nums:
                if n not in used:
                    # Choose an unused number
                    path.append(n)
                    used.add(n)

                    dfs()

                    # Backtrack: make the number available again
                    path.pop()
                    used.remove(n)

        dfs()
        return res