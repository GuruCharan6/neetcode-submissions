# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        if root is None:
            return ""
        out=[]
        queue=deque([root])
        while queue:
            node=queue.popleft()
            if node is None:
                out.append("#")
                continue
            out.append(str(node.val))
            queue.append(node.left)
            queue.append(node.right)
        return ",".join(out)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data=="":
            return None
        val=data.split(",")
        root=TreeNode(int(val[0]))
        i=1
        queue=deque([root])
        while queue:
            node=queue.popleft()
            if val[i]!="#":
                node.left=TreeNode(int(val[i]))
                queue.append(node.left)
            i+=1
            if val[i]!="#":
                node.right=TreeNode(int(val[i]))
                queue.append(node.right)
            i+=1
        return root