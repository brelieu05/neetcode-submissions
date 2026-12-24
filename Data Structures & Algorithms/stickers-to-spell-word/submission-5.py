from functools import lru_cache
class Solution:
    def minStickers(self, stickers: List[str], target: str) -> int:
        # @lru_cache
        # def dfs(i, target):
        #     if len(target) == 0:
        #       return 0

        #     if i >= len(stickers) and len(target) > 0:
        #       return float('inf')

        #     # O(2^m) - because each character can be removed or retained

        #     # O(n) for each sticker

        #     # skip
        #     skip = dfs(i + 1, target)

        #     # take
        #     remaining = target

        #     for letter in stickers[i]: # O(k)
        #         remaining = remaining.replace(letter, "", 1) # O(m)
            
        #     take = float('inf')

        #     if remaining != target:
        #         take = 1 + dfs(i, remaining)

        #     return min(skip, take)

        # res = dfs(0, target)
        # return res if res != float('inf') else -1
    

    # Time complexity with memoization is calculated by counting the number of unique DFS states
    # n - number of stickers
    # m - letters in target
    # 2^m - possible remaining target strings because each character can be either removed or retained
    # k - maximum length of stickers[i]


    # Time complexity: O(n * 2^m * m * k)


    # i : O(n) possible sticker indicies
    # target: O(2^m) possible remaining strings
    # m : each target string contains up to m characters so storing it requires O(m) space

    # Space complexity: O(n * 2^m * m)

        stickCount = []
        for s in stickers:
            stickCount.append({})
            for c in s:
                stickCount[-1][c] = 1 + stickCount[-1].get(c, 0)


        dp = {} # key = subsequence of target string : val = min num of stickers

        def dfs(t, stick):
            if t in dp:
                return dp[t]

            res = 1 if stick else 0
            remainT = ""


            for c in t:
                if c in stick and stick[c] > 0:
                    stick[c] -= 1
                else:
                    remainT += c

            if remainT:
                used = float('inf')
                for s in stickCount:
                    if remainT[0] not in s:
                        continue
                    used = min(used, dfs(remainT, s.copy()))
                dp[remainT] = used

                res += used
            return res
            

        res = dfs(target, {})
        return res if res != float('inf') else -1
            
            











