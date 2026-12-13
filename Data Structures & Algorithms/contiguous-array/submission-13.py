class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        ones = 0 
        zeros = 0
        res = 0
        diff_index = {}
        
        for i, n in enumerate(nums):
            if n == 0:
                zeros += 1
            else:
                ones += 1
            
            if (ones - zeros) not in diff_index:
                diff_index[(ones - zeros)] = i
            
            if ones == zeros:
                res = ones + zeros
            else:
                index = diff_index[ones - zeros]
                res = max(res, i - index)
        return res