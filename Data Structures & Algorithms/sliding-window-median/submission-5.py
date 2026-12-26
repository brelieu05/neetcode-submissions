from sortedcontainers import SortedList

class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        # # [1,3,-1,-3,5,3,6,7]
        # #  l    r

        # # heap = [-3, -1, 3]
        # # res = [1]
        # l, r = 0, 0
        # heap = []
        # res = []

        # while r < len(nums): # O(n)
        #     heapq.heappush(heap, nums[r]) # O(log k)
            
        #     if r - l < k - 1:
        #         r += 1
        #         continue

        #     if k % 2 == 0: # even
        #         val2 = heapq.nsmallest(k, heap)[k // 2 - 1] # O(k log k)
        #         val1 = heapq.nsmallest(k, heap)[k // 2] # O(k log k)
        #         res.append((val1 + val2) / 2)
        #     else: # odd
        #         res.append(heapq.nsmallest(k, heap)[k // 2])

        #     heap.remove(nums[l]) # O(k)
        #     heapq.heapify(heap) # O(k)
        #     l += 1
        #     r += 1


        # return res

        # # make heap

        # # slide window O(n)

        #     # add to heap O(n log n)

        #     # peek k // 2 times O(k log k)
        #         # if odd, just get middle value
        #         # if even, get (k//2 + k // 2 - 1) / 2

        #     # remove left side of heap O(k)

        # # time complexity: O(nk log k)
        # # space: O(k)

        # small, large = [], [] # 2 max heaps
        # d = defaultdict(int)


        # # adding everything to k elements to small
        # for i in range(k):
        #     heapq.heappush(small, -nums[i]) 
        
        # # moving the largest k//2 elements from small to large
        # for i in range(k // 2):
        #     heapq.heappush(large, -heapq.heappop(small))

        # # adding the median, which is the largest element in small
        # res = [-small[0] if k % 2 else (large[0] - small[0]) / 2]

        # # go thru each element from k to len(nums)
        # for i in range(k, len(nums)):
        #     d[nums[i - k]] += 1

        #     # if the just deleted element is in the small heap -> -1, else mark it as 1 because its in the large heap
        #     balance = -1 if small and nums[i - k] <= -small[0] else 1

        #     # determine if the current number should go into the small heap or should it go into the large heap, change balance accordingly
        #     if small and nums[i] <= -small[0]:
        #         heapq.heappush(small, -nums[i])
        #         balance += 1
        #     else:
        #         heapq.heappush(large, nums[i])
        #         balance -= 1

        #     # rebalance it depending if balance is positive or negative
        #     if balance > 0:
        #         heapq.heappush(large, -heapq.heappop(small))
        #     if balance < 0:
        #         heapq.heappush(small, -heapq.heappop(large))

        #     # here instead of deleting immediately, we do a lazy deletion -- this is where we have that dictionary that marks the element and the amount it needs to be deleted.

        #     # once we that element is at the top of the heap, we then get to delete it instead of spending computation to find and delete it
        #     while small and d[-small[0]] > 0:
        #         d[-heapq.heappop(small)] -= 1

        #     while large and d[large[0]] > 0:
        #         d[heapq.heappop(large)] -= 1

        #     res.append(-small[0] if k & 1 else (large[0] - small[0]) / 2)
        
        # return res



        # small, large = [], []
        # d = defaultdict(int)


        # for i in range(k):
        #     heapq.heappush_max(small, nums[i])
        
        # for i in range(k // 2):
        #     heapq.heappush(large, heapq.heappop_max(small))

        # res = [small[0] if k & 1 else (small[0] + large[0]) / 2]

        # for i in range(k, len(nums)):
        #     d[nums[i - k]] += 1

        #     balance = -1 if small and nums[i - k] <= small[0] else 1

        #     if small and nums[i] <= small[0]:
        #         heapq.heappush_max(small, nums[i])
        #         balance += 1
        #     else:
        #         heapq.heappush(large, nums[i])
        #         balance -= 1

        #     if balance > 0:
        #         heapq.heappush(large, heapq.heappop_max(small))
        #     if balance < 0:
        #         heapq.heappush_max(small, heapq.heappop(large))

        #     while small and d[small[0]] > 0:
        #         d[heapq.heappop_max(small)] -= 1
        #     while large and d[large[0]] > 0:
        #         d[heapq.heappop(large)] -= 1

        #     # small having more is +1
        #     # large having more is -1

        #     res.append(small[0] if k & 1 else (small[0] + large[0]) / 2)


        # return res


        window = SortedList()
        res = []
        for i in range(len(nums)):
            window.add(nums[i])
            if i >= k:
                window.remove(nums[i - k])
            if i >= k - 1:
                if k % 2 == 1:
                    res.append(float(window[k // 2]))
                else:
                    res.append((window[k // 2 - 1] + window[k // 2]) / 2)
        return res


