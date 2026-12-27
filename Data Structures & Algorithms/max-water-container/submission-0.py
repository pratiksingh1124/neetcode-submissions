class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        max_water = 0

        while left < right:
            # Calculate the area using the shorter bar
            width = right - left
            height = min(heights[left], heights[right])
            max_water = max(max_water, width * height)

            # Move the pointer with the shorter bar
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return max_water