class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_index = {}
        left = 0
        max_length = 0

        for right in range(len(s)):
            char = s[right]

            # If character is repeated within the window
            if char in char_index and char_index[char] >= left:
                left = char_index[char] + 1

            # Update the latest index of the character
            char_index[char] = right

            # Update maximum substring length
            max_length = max(max_length, right - left + 1)

        return max_length
