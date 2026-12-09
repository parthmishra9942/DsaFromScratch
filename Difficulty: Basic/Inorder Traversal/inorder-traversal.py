
class Solution:
    def inOrder(self, root):
        result = []

        def inorder(node):
            if node is None:
                return

            inorder(node.left)       # Visit left subtree
            result.append(node.data) # Visit root
            inorder(node.right)      # Visit right subtree

        inorder(root)
        return result
