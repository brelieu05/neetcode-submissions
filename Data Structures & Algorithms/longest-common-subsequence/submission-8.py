class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        

        # dp - either take or not take the letter
            # n is the total number of characters in min(text1,text2)
            # O(2^n) because 2 choices per text
            # O(k) - where k is the stack trace?

        # dfs(i, j) - goes through each index i for text1 and j for text2
            # base case -> no more text in i or j
            # if text1[i] == text2[j] -> i += 1, j += 1 res += 1
            # choice:
                # increment i or increment j
            # returns the maximum length of the longest common subsequence

        

        n, m = len(text1), len(text2)
        memo = {}
        def dfs(i, j):
            if (i, j) in memo:
                return memo[(i, j)]

            if i >= n and j >= m:
                return 0

            if i < n and j < m and text1[i] == text2[j]:
                return 1 + dfs(i + 1, j + 1)

            move_i = dfs(i + 1, j) if i + 1 < n else 0
            move_j = dfs(i, j + 1) if j + 1 < m else 0

            memo[(i, j)] = max(move_i, move_j)

            return memo[(i, j)]

        
        return dfs(0, 0) 
