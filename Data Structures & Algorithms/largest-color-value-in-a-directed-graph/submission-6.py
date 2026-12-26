class Solution:
    def largestPathValue(self, colors: str, edges: List[List[int]]) -> int:
        # if not edges:
        #     return 1
        # adj_list = defaultdict(list) # {key (starting_node) : val ([edges])}

        # memo = {}

        # for start, end in edges:
        #     if start == end:
        #         return -1
        #     adj_list[start].append(end)
        
        # def dfs(i, freq, cycle):
        #     if i in memo:
        #         return memo[i]
                
        #     if i in cycle:
        #         return -1

        #     freq[colors[i]] += 1
        #     cycle.add(i)

        #     res = max(freq.values())

        #     for nei in adj_list[i]:
        #         val = dfs(nei, freq, cycle)
        #         if val == -1:
        #             return -1
        #         res = max(val, res)

        #     freq[colors[i]] -= 1
        #     cycle.remove(i)
        #     return res


        # freq = defaultdict(int)
        # res = 0
        # for i in range(len(colors)):
        #     cycle = set() # (index, letter)
        #     val = dfs(i, freq, cycle)
        #     if val == -1:
        #         return -1
        #     res = max(val, res)
        # return res

        adj = defaultdict(list)
        for src, dst in edges:
            adj[src].append(dst)
        
        # return max freq of color
        def dfs(node):
            if node in path:
                return float('inf')
            if node in visit:
                return 0
            
            visit.add(node)
            path.add(node)

            colorIndex = ord(colors[node]) - ord('a')
            count[node][colorIndex] = 1

            for nei in adj[node]:
                if dfs(nei) == float('inf'):
                    return float('inf')
                for c in range(26):
                    count[node][c] = max(count[node][c], (1 if c == colorIndex else 0) + count[nei][c])

            path.remove(node)
            return max(count[node])

        n = len(colors)
        res = 0
        visit, path = set(), set()
        count = [[0] * 26 for i in range(n)] # Map count[node][color] -> max freq color
        for i in range(n):
            res = max(res, dfs(i))
        return res if res != float('inf') else -1


        