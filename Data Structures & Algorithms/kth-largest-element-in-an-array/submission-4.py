class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []

        for num in nums:
            heapq.heappush_max(heap, num)

        val = -1
        for i in range(k):
            val = heapq.heappop_max(heap)

        return val
