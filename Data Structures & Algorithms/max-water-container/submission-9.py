class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        water = 0
        while l < r:
            if heights[l] > heights[r]:
                water = max(water, (r - l) * heights[r])
                r -= 1
            else:
                water = max(water, (r - l) * heights[l])
                l += 1
        return water