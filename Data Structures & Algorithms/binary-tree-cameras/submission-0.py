# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minCameraCover(self, root: Optional[TreeNode]) -> int:
        NOT_MONITORED, HAS_CAMERA, MONITORED = 0, 1, 2
        cameras = 0

        # sets variable cameras to the minimum number of cameras needed
        # goes from bottom up of the tree, checking if cameras are monitored or not, if not, it will send that info up and add one camera
        # once it goes up, it will set that parent node to have a camera, then it will send that info about the camera to the grandparent and set it to monitored
        def dfs(node):
            nonlocal cameras
            if not node:
                return MONITORED # double check this
            left, right = dfs(node.left), dfs(node.right)
            if left == NOT_MONITORED or right == NOT_MONITORED:
                cameras += 1
                return HAS_CAMERA
            if left == HAS_CAMERA or right == HAS_CAMERA:
                return MONITORED
            return NOT_MONITORED

        if dfs(root) == NOT_MONITORED:
            cameras += 1

        return cameras