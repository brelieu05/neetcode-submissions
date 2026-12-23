# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        def merge(l1, l2):
            dummy = curr = ListNode()

            while l1 and l2:
                val1, val2 = l1.val, l2.val

                if val1 < val2:
                    curr.next = l1
                    l1 = l1.next
                else:
                    curr.next = l2
                    l2 = l2.next
                curr = curr.next
            
            if l1:
                curr.next = l1
            if l2:
                curr.next = l2


            return dummy.next

        if not lists or len(lists) == 0:
            return None

        res = lists
        while len(res) > 1:
            merged = []

            for i in range(0, len(res), 2):
                l1 = res[i]
                l2 = res[i + 1] if (i + 1) < len(res) else None
                merged.append(merge(l1, l2))
            res = merged
        return res[0] 
