class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        rows, cols = len(word2), len(word1)
        grid = [[0] * (cols + 1) for _ in range(rows + 1)]
        for c in range(len(word1) + 1):
            grid[0][c] = c
        for r in range(len(word2) + 1):
            grid[r][0] = r
        for r in range(1, rows + 1):
            for c in range(1, cols + 1):
                if word2[r - 1] == word1[c - 1]:
                    grid[r][c] = grid[r-1][c-1]
                else:
                    replace = grid[r-1][c-1]
                    delete = grid[r][c-1]
                    insert = grid[r-1][c]
                    grid[r][c] = 1 + min(replace, delete, insert)
        return grid[-1][-1]