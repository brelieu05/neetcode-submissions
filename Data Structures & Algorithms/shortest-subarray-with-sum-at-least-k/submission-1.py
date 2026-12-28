class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        # n = len(nums)
        
        # memo = {}
        # # returns the sum of the smallest length contiguous subarray 
        # def dfs(i, total):
        #     if (i, total) in memo:
        #         return memo[(i, total)]
        #     if i >= n:
        #         if total < k:
        #             return float('inf')
        #         return 0
            
        #     # take/continue subarray
        #     take = 1 + dfs(i + 1, total + nums[i])

        #     # skip/break subarray
        #     skip = dfs(i + 1, 0)   


        #     memo[(i, total)] = min(take, skip)
        #     return memo[(i, total)]

        
        # res = dfs(0, 0)
        # return res if res != float('inf') else -1


        res = float('inf')
        cur_sum = 0
        min_heap = [] # (prefix_sum, end_idx)

        for r in range(len(nums)):
            cur_sum += nums[r]

            if cur_sum >= k:
                res = min(res, r + 1)

            # find the min window ending at r
            while min_heap and cur_sum - min_heap[0][0] >= k:
                prefix, end_idx = heapq.heappop(min_heap)
                res = min(res, r - end_idx)
            heapq.heappush(min_heap, (cur_sum, r))
            

        return -1 if res == float('inf') else res


