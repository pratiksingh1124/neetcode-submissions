# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
         if not root:
            return ""
            

         result = []
         queue = [root]
         i = 0

        # Level order traversal
         while i < len(queue):
            node = queue[i]
            i += 1

            if node:
                result.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                result.append("null")

        # Remove trailing nulls
         while result and result[-1] == "null":
            result.pop()

         return ",".join(result)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None

        values = data.split(",")

        root = TreeNode(int(values[0]))
        queue = [root]
        i = 1
        j = 0

        # Rebuild tree using BFS
        while j < len(queue) and i < len(values):
            node = queue[j]
            j += 1

            # Left child
            if values[i] != "null":
                node.left = TreeNode(int(values[i]))
                queue.append(node.left)
            i += 1

            # Right child
            if i < len(values):
                if values[i] != "null":
                    node.right = TreeNode(int(values[i]))
                    queue.append(node.right)
                i += 1

        return root