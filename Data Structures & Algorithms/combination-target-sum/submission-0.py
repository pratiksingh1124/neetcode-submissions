class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        result = []
        path = []

        def backtrack(start, total):

            # Target reached
            if total == target:
                result.append(path[:])
                return

            # Try all possible numbers
            for i in range(start, len(nums)):

                # Skip if sum exceeds target
                if total + nums[i] > target:
                    continue

                path.append(nums[i])

                # Pass i (not i+1) because reuse is allowed
                backtrack(i, total + nums[i])

                # Undo the choice
                path.pop()

        backtrack(0, 0)

        return result