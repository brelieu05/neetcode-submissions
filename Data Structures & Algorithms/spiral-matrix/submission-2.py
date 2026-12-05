class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        left, right = 0, len(matrix[0])
        top, bottom = 0, len(matrix)

        while left < right and top < bottom:
            # get all values in top row
            for c in range(left, right):
                res.append(matrix[top][c])
            top += 1

            # get all values in right column
            for r in range(top, bottom):
                res.append(matrix[r][right - 1])
            right -= 1

            # why do we need this here?
            if not (left < right and top < bottom):
                break
                

            # get all values in bottom row

            # why is there a bottom - 1 here?
            for c in range(right - 1, left - 1, -1):
                res.append(matrix[bottom - 1][c])
            bottom -= 1


            # get all values in left column
            for r in range(bottom - 1, top - 1, -1):
                res.append(matrix[r][left])
            left += 1



        return res