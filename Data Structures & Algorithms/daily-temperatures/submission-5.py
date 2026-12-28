class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] # (temp, idx)

        for idx, temp in enumerate(temperatures):
            while stack and stack[-1][0] < temp:
                stackTemp, stackIdx = stack.pop()
                res[stackIdx] = idx - stackIdx
            stack.append((temp, idx))
        

        return res

        # res = [1, 4, 1, 2, 1, 0, 0]

        # [30,38,30,36,35,40,28]
        #                 ^

