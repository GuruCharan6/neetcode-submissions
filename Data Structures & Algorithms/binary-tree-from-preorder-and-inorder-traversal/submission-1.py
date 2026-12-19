# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        index={val:i for i,val in enumerate(inorder)}
        pre=0
        def build(lo,hi):
            nonlocal pre
            if lo>hi:
                return None
            val=preorder[pre]
            pre+=1
            root=TreeNode(val)
            mid=index[val]
            root.left=build(lo,mid-1)
            root.right=build(mid+1,hi)
            return root
        return build(0,len(inorder)-1)
        