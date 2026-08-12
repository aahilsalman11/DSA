class TreeNode:
    def __init__(self,data):
        self.right = None
        self.left = None
        self.data = data

root = TreeNode(4)       
root.left = TreeNode(5)
root.right = TreeNode(9)

root.left.left = TreeNode(3)
root.left.right = TreeNode(2)
root.right.left = TreeNode(1)

def inorder_traversal(root):
    if root.left != None:
        inorder_traversal(root.left)
    print(root.data) 
    if root.right != None:      
        inorder_traversal(root.right)
print("Inorder Traversal of the tree is:")
inorder_traversal(root)

def preorder_traversaL(root):
    print(root.data)
    if root.left != None:
        preorder_traversaL(root.left)
    if root.right != None:
        preorder_traversaL(root.right)
print("Preorder Traversal of the tree is:")
preorder_traversaL(root)

def postorder_traversal(root):
    if root.left != None:
        postorder_traversal(root.left)
    if root.right != None:
        postorder_traversal(root.right)
    print(root.data)
print("Postorder Traversal of the tree is:")
postorder_traversal(root)        