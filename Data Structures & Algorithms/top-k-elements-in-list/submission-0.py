class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}  # Dictionary

        # Count frequencies
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1

        # Sort numbers by frequency
        sorted_nums = sorted(freq, key=lambda x: freq[x], reverse=True)

        return sorted_nums[:k]