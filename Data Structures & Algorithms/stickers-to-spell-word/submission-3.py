from functools import lru_cache
class Solution:
    def minStickers(self, stickers: List[str], target: str) -> int:
        @lru_cache
        def dfs(i, target):
            if len(target) == 0:
              return 0

            if i >= len(stickers) and len(target) > 0:
              return float('inf')


            # skip
            skip = dfs(i + 1, target)

            # take
            remaining = target

            for letter in stickers[i]:
                remaining = remaining.replace(letter, "", 1)
            
            take = float('inf')

            if remaining != target:
                take = 1 + dfs(i, remaining)

            return min(skip, take)

        res = dfs(0, target)
        return res if res != float('inf') else -1






