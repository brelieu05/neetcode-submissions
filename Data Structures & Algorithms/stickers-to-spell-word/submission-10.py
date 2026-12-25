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

        dp = {}

        dp[""] = 0
        
        @lru_cache(None)
        def dfs(target):
            if target in dp:
                return dp[target]

            if len(target) == 0:
                return 0
            
            targetFreq = Counter(target)

            res = float('inf')
            for sticker in stickersFreq:
                newTarget = []
                remainingFreq = targetFreq.copy()

                for k, v in remainingFreq.items():
                    if k in sticker and remainingFreq[k] > 0:
                        remainingFreq[k] -= sticker[k]
                        remainingFreq[k] = max(0, remainingFreq[k])

                    newTarget.extend([k] * remainingFreq[k])

                newTarget = ''.join(sorted(newTarget))
                if len(newTarget) == len(target):
                    continue
                res = min(res, 1 + dfs(newTarget))
            
                dp[newTarget] = res
            return res

            
            # targetFreq = {"a" : 0, "b" : 0, "c" : 0}
            #                                   k    v
            # stickersFreq = [{"a" : 1, "b" : 1}, {"b" : 1, "c" : 1}]
            #                                              i


            # newTarget = []



                


                
                
                

        res = dfs(target)
        return res if res != float('inf') else -1



        # Time complexity: O(m * k * 2^n)
        # Space complexity: O(m * k + 2^n)
        