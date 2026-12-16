class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        if not board or not board[0]:
            return []

        # Step 1: Build Trie using dictionaries
        root = {}

        for word in words:
            node = root

            for ch in word:
                if ch not in node:
                    node[ch] = {}

                node = node[ch]

            node['$'] = word

        rows, cols = len(board), len(board[0])
        result = []

        # Step 2: DFS
        def dfs(r, c, node):

            ch = board[r][c]

            if ch not in node:
                return

            curr = node[ch]

            # Step 3: Check if word exists
            if '$' in curr:
                result.append(curr['$'])
                del curr['$']

            # Step 4: Mark visited
            board[r][c] = '#'

            # Step 5: Explore 4 directions
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:

                nr = r + dr
                nc = c + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    board[nr][nc] != '#'):

                    dfs(nr, nc, curr)

            # Step 6: Backtrack
            board[r][c] = ch

            # Step 7: Trie pruning
            if not curr:
                del node[ch]

        # Step 8: Start DFS from every cell
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return result

       