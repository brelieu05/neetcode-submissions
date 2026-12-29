class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        q = deque() # (cur_sum, idx)
        res = float('inf')
        cur_sum = 0

        for r in range(len(nums)):
            cur_sum += nums[r]

            if cur_sum >= k:
                res = min(res, r + 1)

            # if the cur_sum >= k, then try popleft of deque as much as cur_sum is still >= k

            while q and cur_sum - q[0][0] >= k:
                q_sum, q_idx = q.popleft()
                res = min(res, r - q_idx)

            # maintain monotonic decreasing deque
            while q and q[-1][0] >= cur_sum:
                q.pop()

            q.append((cur_sum, r))


        return res if res != float('inf') else -1 
    