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

        tmp = [c for c in target]
        target = ''.join(sorted(tmp))

        stickCount = []
        for s in stickers:
            stickCount.append(Counter(s))

        dp = {}
        dp[""] = 0

        def dfs(t):
            if t in dp:
                return dp[t]

            tarMp = Counter(t)
            res = float('inf')
            for s in stickCount:
                if t[0] not in s:
                    continue
                remainT = []
                for c in tarMp:
                    if tarMp[c] > s[c]:
                        remainT.extend([c] * (tarMp[c] - s[c]))
                
                remainT = ''.join(sorted(remainT))
                res = min(res, 1 + dfs(remainT))
            
            dp[t] = res
            return res

        ans = dfs(target)
        return -1 if ans == float('inf') else ans
        