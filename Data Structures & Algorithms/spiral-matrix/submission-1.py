class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        l, r = 0, len(matrix[0]) - 1
        t, b = 0, len(matrix) - 1

        res = []

        while l <= r and t <= b:
            if t == b:
                res += matrix[t][l:r+1]
                break

            # Only one column remains
            if l == r:
                for i in range(t, b + 1):
                    res.append(matrix[i][l])
                break
                
            # the first row
            res += matrix[t][l:r+1]

            # last column, except first and last row
            for i in range(t + 1, b):
                res.append(matrix[i][r])

            if t < b:
                res += matrix[b][r:l:-1]

            for i in range(b, t, -1):
                res.append(matrix[i][l])

            l += 1
            r -= 1
            t += 1
            b -= 1

        
        return res
    
        
            
            


        
