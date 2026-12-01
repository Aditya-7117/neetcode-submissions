class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        original = x
        res = 0

        while x:
            digit = x % 10          # Extract rightmost digit
            res = res * 10 + digit  # Append digit to reversed number
            x = x // 10             # Remove rightmost digit

        return res == original