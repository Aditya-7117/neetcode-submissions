class Solution:
    def climbStairs(self, n: int) -> int:
        # Last two positions each have one way to reach the top
        second_last, last = 1, 1

        # n + 1 total positions, 2 already initialized
        for i in range(n - 1):
            tmp = second_last

            # Calculate the preceding position using both future positions
            second_last = second_last + last
            last = tmp  # Shift both variables one position backwards

        return second_last