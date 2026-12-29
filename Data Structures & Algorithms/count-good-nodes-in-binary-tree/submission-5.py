# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        # returns the number of nodes that are good
        def dfs(node, maxSeen):
            if not node:
                return 0


            left, right = node.left, node.right
            goodNode = 0

            # if node is greater than maxSeen, then it must be good, since all the previous nodes were smaller
            if node.val >= maxSeen:
                goodNode = 1

            maxSeen = max(maxSeen, node.val)
            return goodNode + dfs(left, maxSeen) + dfs(right, maxSeen)

            

        return dfs(root, float('-inf'))


        


