class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # monotonic increasing (index, height)
        res = 0

        for i, h in enumerate(heights):

            # pop to keep it monotonic increasing
            minIndex = i

            while stack and stack[-1][1] >= h: 
                # calculate largest rectangle
                stackIdx, stackHeight = stack.pop()
                area = stackHeight * (i - stackIdx)
                res = max(res, area) 

                # since the stack is monotonically increasing, we know that when we popped, a smaller height came in, thus that smaller height can have a starting index of the taller-popped-height. 
                minIndex = stackIdx
            
            stack.append((minIndex, h))

        for i, h in stack:
            area = h * (len(heights) - i)
            res = max(res, area)

        return res

    # stack = [(0, 1), (2, 2)]
    # res = 7
    
    # [7,1,7,2,2,4]
    #            ^