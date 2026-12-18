class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l, r = 0, k - 1
        heap = []
        res = []

        for i in range(l, r):
            heapq.heappush_max(heap, (nums[i], i + k))
        
        while r < len(nums):
            heapq.heappush_max(heap, (nums[r], r + k))

            # update heap with new right element
            while heap and heap[0][1] <= r:
                heapq.heappop_max(heap)

            res.append(heap[0][0])


            l += 1
            r += 1

        return res


        # [1,2,1,0,4,2,6]
        # [2, 1, 1]
        # []

