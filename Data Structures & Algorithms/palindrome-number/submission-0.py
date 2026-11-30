class Solution:
    def isPalindrome(self, x: int) -> bool:
        # Negative numbers cannot be palindromes due to the minus sign
        if x < 0:
            return False

        # Find the place value of the leftmost digit (1, 10, 100...)
        div = 1
        while x >= 10 * div:
            div *= 10

        while x:
            # Extract the two outermost digits
            right = x % 10
            left = x // div

            if left != right:
                return False

            # Remove leftmost digit using modulo, rightmost using division
            x = (x % div) // 10

            # Two digits removed, so reduce divisor by two place values
            div //= 100

        return True