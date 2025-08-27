class Node:
    def __init__(self, data):
        self.data = data
        self.left_child = None
        self.right_child = None 

#n1 = Node('root node')
#n2 = Node('left child node')
#n3 = Node('right child node')
#n4 = Node('left grandchild node')

#n1.left_child = n2
#n1.right_child = n3
#n2.left_child = n4

a = Node('A')
b = Node('B')
c = Node('C')
d = Node('D')
e = Node('E')
f = Node('F')
g = Node('G')
h = Node('H')

a.left_child = b
a.right_child = c
b.left_child = d
b.right_child = e
c.right_child = f
d.left_child = g
d.right_child = h

#current = n1
#while current:
#    print(current.data)
#    current = current.left_child 

result_in = []
def inorder(root_node): 
    current = root_node
    if current is None:
        return
    
    inorder(current.left_child)
    result_in.append(current.data)
    inorder(current.right_child)
    return result_in

result_pre = []
def preorder(root_node): 
    current = root_node
    if current is None:
        return
    
    result_pre.append(current.data)
    preorder(current.left_child)
    preorder(current.right_child)
    return result_pre

result_pos = []
def posorder(root_node): 
    current = root_node
    if current is None:
        return
    
    posorder(current.left_child)
    posorder(current.right_child)
    result_pos.append(current.data)
    return result_pos

if __name__ == '__main__':
    print(inorder(a))
    print(preorder(a))
    print(posorder(a))