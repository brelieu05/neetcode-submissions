class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        
        # [1,0,2,3,5], k = 4
        # l = 5
        # r = 11
        # mid = 8
        # count = 1
        # total = 0
        # res = 


        # koko's binary search problem?
        def findLargest(mid):
            subArrays = 0
            curSum = 0

            for num in nums:
                curSum += num
                if curSum > mid:
                    subArrays += 1
                    curSum = num

            return subArrays + 1 <= k

        l, r = max(nums), sum(nums)
        res = r


        while l <= r:
            mid = (l + r) // 2

            if findLargest(mid): # lower the sum cap
                res = min(res, mid)
                r = mid - 1
            else: # increase sum cap
                l = mid + 1

        return res
