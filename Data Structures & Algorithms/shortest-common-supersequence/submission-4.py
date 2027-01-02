from functools import lru_cache

class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
        
        # dp(i, j, subsequence) - will decide to take a character from str1 or str2, increment depending on which one i choose
            # prioritize to increment both by choosing bot whenever possible

            # returns the min(count)

        
        n, m = len(str1), len(str2)
        res, minCount = "", float('inf')

        memo = {}
        
        def dfs(i, j):
            nonlocal minCount
            nonlocal res

            if i == n:
                return m - j

            if j == m:
                return n - i

            if (i, j) in memo:
                return memo[(i, j)]

            if i >= n and j >= m:
                return 0

            if i < n and j < m and str1[i] == str2[j]:
                memo[(i, j)] = dfs(i + 1, j + 1) + 1
                return memo[(i, j)]

            # take i
            take_i = dfs(i + 1, j) + 1 if i < n else float('inf')

            # take j
            take_j = dfs(i, j + 1) + 1 if j < m else float('inf')

            if take_i == take_j:
                if ord(str1[i]) < ord(str2[j]):
                    memo[(i, j)] = take_i
                else:
                    memo[(i, j)] = take_j
            else:
                memo[(i, j)] = min(take_i, take_j)
            return memo[(i, j)]
        i, j = 0, 0
        res = []

        while i < n and j < m:
            if str1[i] == str2[j]:
                res.append(str1[i])
                i += 1
                j += 1
            elif dfs(i + 1, j) < dfs(i, j + 1):
                res.append(str1[i])
                i += 1
            else:
                res.append(str2[j])
                j += 1
        
        if i < n:
            res.extend(str1[i:])
        elif j < m:
            res.extend(str2[j:])


        return ''.join(res)