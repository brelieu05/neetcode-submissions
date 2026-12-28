class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        
        jobTimes = list(sorted(zip(startTime, endTime, profit)))
        n = len(jobTimes)

        def binary_search(l, r, lastEndTime):
            while l <= r:
                mid = (l + r) // 2
                if jobTimes[mid][0] < lastEndTime:
                    l = mid + 1
                else:
                    r = mid - 1 
            return l

        memo = {}

        # will return the maximum profit achievable where no two selected jobs overlap in their time range
        def dfs(i): 
            if i in memo:
                return memo[i]
            if i >= n:
                return 0
            
            # take, find the next possible jobTime
            index = binary_search(i + 1, n - 1, jobTimes[i][1])
            
            take = jobTimes[i][2] + dfs(index)
            # skip
            skip = dfs(i + 1)

            memo[i] = max(take, skip)
            return memo[i]

        return dfs(0)