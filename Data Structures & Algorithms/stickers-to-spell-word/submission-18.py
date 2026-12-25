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

        stickersFreq = []
        
        for sticker in stickers:
            stickersFreq.append(Counter(sticker))

        target = ''.join(sorted(target))

        memo = {}
        memo[""] = 0

        def dfs(target):
            if target in memo:
                return memo[target]

            if len(target) == 0:
                return 0

            res = float('inf')

            targetFreq = Counter(target)

            for sticker in stickersFreq:
                remainingTarget = targetFreq.copy()
                
                if target[0] not in sticker:
                    continue

                newTarget = []
                for k, v in remainingTarget.items():
                    if k in sticker and remainingTarget[k] > 0:
                        remainingTarget[k] -= sticker[k]
                        remainingTarget[k] = max(0, remainingTarget[k])
                    newTarget.extend([k] * remainingTarget[k])

                newTarget = ''.join(sorted(newTarget))
                res = min(res, 1 + dfs(newTarget))
            memo[target] = res
            
            return res


        res = dfs(target)
        return res if res != float('inf') else -1

        # Time complexity: O(m * k * 2^n)
        # Space complexity: O(m * k + 2^n)
        