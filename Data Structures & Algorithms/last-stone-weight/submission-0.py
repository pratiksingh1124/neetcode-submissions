class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        while len(stones) > 1:
            stones.sort()

            x = stones.pop()      # Heaviest stone
            y = stones.pop()      # Second heaviest stone

            if x != y:
                stones.append(x - y)

        return stones[0] if stones else 0

