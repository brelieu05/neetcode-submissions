class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        jobTimes = list(sorted(zip(startTime, endTime, profit)))
        memo = {}

        def binary_search(l, r, lastEndTime):
            while l <= r:
                mid = (l + r) // 2
                if jobTimes[mid][0] < lastEndTime:
                    l = mid + 1
                else:
                    r = mid - 1
            return l

        # return the maximum profit such that no two selected jobs overlap in their time ranges
        def dfs(i):
            if i in memo:
                return memo[i]
                
            if i >= len(jobTimes):
                return 0
            
            # take, since we sorted the jobTimes, we can use binary search to reduce the amount of choices we need and go straight to the next valid index
            nextIndex = binary_search(i + 1, len(jobTimes) - 1, jobTimes[i][1])
            take = jobTimes[i][2] + dfs(nextIndex)
            
            # skip
            skip = dfs(i + 1)
            memo[i] = max(take, skip)

            return memo[i]

            
        return dfs(0)
