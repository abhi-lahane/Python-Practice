
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert
    def insert(self, newnode):
        if self.root == None:
            self.root = newnode
            return

        temp = self.root

        while True:
            if newnode.data < temp.data:
                if temp.left == None:
                    temp.left = newnode
                    return
                else:
                    temp = temp.left
            else:
                if temp.right == None:
                    temp.right = newnode
                    return
                else:
                    temp = temp.right

    # Delete
    def delete(self, rt, val):
        if rt is None:
            return rt

        if val < rt.data:
            rt.left = self.delete(rt.left, val)

        elif val > rt.data:
            rt.right = self.delete(rt.right, val)

        else:
            if rt.left is None:
                return rt.right

            if rt.right is None:
                return rt.left

            succ = self.get_successer(rt)
            rt.data = succ.data
            rt.right = self.delete(rt.right, succ.data)

        return rt

    # Get Successor
    def get_successer(self, rt):
        temp = rt.right

        while temp.left is not None:
            temp = temp.left

        return temp

    # Inorder
    def inorder(self, r):
        if r == None:
            return

        self.inorder(r.left)
        print(r.data, end=" ")
        self.inorder(r.right)

    # Preorder
    def preorder(self, r):
        if r == None:
            return

        print(r.data, end=" ")
        self.preorder(r.left)
        self.preorder(r.right)

    # Postorder
    def postorder(self, r):
        if r == None:
            return

        self.postorder(r.left)
        self.postorder(r.right)
        print(r.data, end=" ")


# Main Program
t = BST()

t.insert(Node(50))
t.insert(Node(30))
t.insert(Node(70))
t.insert(Node(20))
t.insert(Node(40))
t.insert(Node(60))
t.insert(Node(80))

print("Inorder:")
t.inorder(t.root)

print("\nPreorder:")
t.preorder(t.root)

print("\nPostorder:")
t.postorder(t.root)

# Delete
t.root = t.delete(t.root, 50)

print("\nAfter Delete:")
t.inorder(t.root)
