class Solution:
    def climbStairs(self, n: int) -> int:
        second_last, last = 1, 1
        
        for i in range(n - 1):
            tmp = second_last
            second_last = second_last + last
            last = tmp
        return second_last