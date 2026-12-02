class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        zero, one = 0, 0
        res = 0

        diff_index = {} # Difference (ones - zeros) -> earliest index

        for i, n in enumerate(nums):
            if n == 0:
                zero += 1
            else:
                one += 1

            # Store only the earliest occurrence to maximize subarray length
            if one - zero not in diff_index:
                diff_index[one - zero] = i

            # Entire subarray from index 0 is balanced
            if one == zero:
                res = one + zero
            else:
                # Same difference repeated means no net imbalance was added
                # Exclude the earlier prefix to obtain a balanced subarray
                index = diff_index[one - zero]
                res = max(res, i - index)
        return res