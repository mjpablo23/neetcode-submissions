# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        q = deque([root])
        res=[]
        # level order traverse
        while q:
            lvl = []
            qlen = len(q)
            for i in range(qlen):
                n = q.popleft()
                lvl.append(n.val)
                # if i == len(q)-1:
                #     res.append(n.val)
                if n.left:
                    q.append(n.left)
                if n.right:
                    q.append(n.right)
            res.append(lvl[-1])
        return res 