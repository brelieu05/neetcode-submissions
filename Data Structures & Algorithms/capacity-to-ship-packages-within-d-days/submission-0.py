class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:

    # traveling salesman problem? -> dp

    # dfs(i, day) -> returns the minimum weight to place on ship in n days
        # base case: no days left or no weights left
        
        # at each day
            # take
                # take next item

            # go to next day


        # return min(take, go to next day)


        def canShip(cap):
            ships, currCap = 1, cap
            for w in weights:
                if currCap - w < 0:
                    ships += 1
                    currCap = cap
                currCap -= w
            return ships <= days

        l, r = max(weights), sum(weights) # O(n)
        res = r

        while l <= r:
            mid = (l + r) // 2

            if canShip(mid):
                res = min(res, mid)
                r = mid - 1
            else:
                l = mid + 1
        return res


        # [1,2,3,4,5]
        # l = 5
        # r = 15

        # mid = 10 -> 2 ships

        # l = 5
        # r = 9
        # mid = 7 -> 2 ships

        # l = 5
        # r = 6
        # mid = 5 -> 4 ships



            


        


    




        