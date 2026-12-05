class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])

        zero_rows, zero_cols = [], []

        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    zero_rows.append(r)
                    zero_cols.append(c)

        for row_num in zero_rows:
            for i in range(COLS):
                matrix[row_num][i] = 0
                

        for col_num in zero_cols:
            for i in range(ROWS):
                matrix[i][col_num] = 0

        