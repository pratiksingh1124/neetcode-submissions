class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        rank = {char: i for i, char in enumerate(order)}
        # Store the rank of each character


        # Compare adjacent words
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]

            for j in range(min(len(w1), len(w2))):
                if rank[w1[j]] < rank[w2[j]]:
                    break  # Correct order
                elif rank[w1[j]] > rank[w2[j]]:
                    return False

            # A longer word cannot come before its prefix
            else:
                if len(w1) > len(w2):
                    return False

        return True
