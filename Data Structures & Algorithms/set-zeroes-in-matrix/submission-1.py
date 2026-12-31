class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows, cols = [False] * len(matrix), [False] * len(matrix[0])

        for r in range(len(rows)):
            for c in range(len(cols)):
                if matrix[r][c] == 0:
                    rows[r] = True
                    cols[c] = True

        for r in range(len(rows)):
            for c in range(len(cols)):
                if rows[r] or cols[c]:
                    matrix[r][c] = 0
        
        return
        