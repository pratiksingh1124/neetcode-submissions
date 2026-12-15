class WordDictionary:

    def __init__(self):
        self.root = {}
        

    def addWord(self, word: str) -> None:
        node = self.root

        for ch in word:
            if ch not in node:
                node[ch] = {}

            node = node[ch]

        node['#'] = True  # Marks end of word
        

    def search(self, word: str) -> bool:
        def dfs(index, node):

            if index == len(word):
                return '#' in node

            ch = word[index]

            if ch == '.':
                # Try every possible character
                for key in node:
                    if key != '#' and dfs(index + 1, node[key]):
                        return True

                return False

            if ch not in node:
                return False

            return dfs(index + 1, node[ch])

        return dfs(0, self.root)
