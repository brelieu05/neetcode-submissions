class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        temp = []
        n = len(matrix)
        for r in range(n):
            for c in range(n):
                temp.append(matrix[r][c])

        for c in range(n):
            for r in range(n - 1, -1, -1):
                matrix[r][c] = temp.pop()

        