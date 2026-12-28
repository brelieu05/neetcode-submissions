class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        # --- Monotonic Deque Solution ---
        d = deque() # (sum, idx)
        cur_sum = 0
        res = float('inf')

        for r in range(len(nums)):
            cur_sum += nums[r]

            if cur_sum >= k:
                res = min(res, r + 1)


            # if we have a sum thats greater than k, try popping the left most number to make it as short as possible
            while d and cur_sum - d[0][0] >= k:
                d_sum, d_idx = d.popleft()
                res = min(res, r - d_idx)

            # maintain monotonic increasing order because we want to remove the adder that's most "hurting" or subtracting from our summation
            while d and d[-1][0] > cur_sum:
                d.pop()

            d.append((cur_sum, r))
            
            
        return res if res != float('inf') else -1

        # d = [(3, 0), (6, 2)]
        # cur_sum = 3
        # res = 0

        # [3,-2,5]
        #  ^
            
