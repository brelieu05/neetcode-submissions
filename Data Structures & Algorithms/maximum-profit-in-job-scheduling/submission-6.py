
from functools import lru_cache
class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        jobTimes = list(sorted(zip(startTime, endTime, profit)))

        def binary_search(l, r, lastEndTime):
            while l <= r:
                mid = (l + r) // 2
                
                if jobTimes[mid][0] < lastEndTime:
                    l = mid + 1
                else:
                    r = mid - 1
            return l

        # return the max profit achievable
        @lru_cache
        def dfs(i):
            if i >= len(jobTimes):
                return 0

            # skip
            skip = dfs(i + 1)
            
            # Find the next compatible job using binary search
            index = binary_search(i + 1, len(jobTimes) - 1, jobTimes[i][1])
            
            # take
            take = jobTimes[i][2] + dfs(index)


            return max(take, skip)
            
        return dfs(0)

        

