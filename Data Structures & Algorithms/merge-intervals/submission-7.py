class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = [intervals[0]]


        for start, end in intervals[1:]:
            l, r = 0, len(res) - 1

            # Find first possible overlapping interval
                # Move as far left as possible
                # This sets the min
            while l <= r:
                mid = (l + r) // 2

                if res[mid][1] < start:
                    l = mid + 1
                else:
                    r = mid - 1

            # Merge all overlapping intervals
                # This sets the max
            i = l

            while i < len(res) and res[i][0] <= end:
                start = min(start, res[i][0])
                end = max(end, res[i][1])
                i += 1

            res[l:i] = [[start, end]]

                

        return res