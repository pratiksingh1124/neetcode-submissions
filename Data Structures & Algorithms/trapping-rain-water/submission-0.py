class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1

        leftMax = 0
        rightMax = 0
        water = 0

        while left < right:
            # Process the side with the smaller height
            if height[left] < height[right]:

                # Update the maximum height on the left
                if height[left] >= leftMax:
                    leftMax = height[left]
                else:
                    # Water trapped = left maximum - current height
                    water += leftMax - height[left]

                left += 1

            else:
                # Update the maximum height on the right
                if height[right] >= rightMax:
                    rightMax = height[right]
                else:
                    # Water trapped = right maximum - current height
                    water += rightMax - height[right]

                right -= 1

        return water
