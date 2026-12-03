class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for a in asteroids:
            while stack and a < 0 and stack[-1] > 0:
                b = stack[-1]
                if abs(b) > abs(a):
                    a = 0
                elif abs(b) == abs(a):
                    stack.pop()
                    a = 0
                else:
                    stack.pop()
            if a:
                stack.append(a)
        return stack
