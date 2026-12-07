class Solution:
    def countServers(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        rowCount = [0] * m
        colCount = [0] * n

        # Count servers in each row and column
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    rowCount[i] += 1
                    colCount[j] += 1

        ans = 0

        # Count servers that can communicate
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1 and (
                    rowCount[i] > 1 or colCount[j] > 1
                ):
                    ans += 1

        return ans
