class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        orignal = x
        res = 0

        while x:
            digit = x % 10
            res = res * 10 + digit
            x = x // 10
        return orignal == res