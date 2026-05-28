# 定义链表节点类
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# 定义单链表类
class LinkedList:
    def __init__(self):
        self.head = None

    # 在链表尾部添加节点
    def append(self, data):
        new_node = Node(data)
        if not self.head: # 如果链表为空，让head指向新节点，新节点变为第一个节点
            self.head = new_node
            return
        # 如果链表不为空，则从链表的头节点开始遍历
        last_node = self.head    
        while last_node.next:
            last_node = last_node.next
        # 使最后一个节点的next指向新节点
        last_node.next = new_node

    # 打印链表
    def display(self):
        elements = []
        current_node = self.head
        while current_node:
            elements.append(current_node.data)
            current_node = current_node.next
        print(" -> ".join(map(str, elements)))

    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head # 让新节点的 next 指针指向原来的头节点（即 self.head 所指向的节点）
        self.head = new_node # 让头指针指向新节点

    def delete_head(self):
        if not self.head:
            return
        self.head = self.head.next
# 使用示例
llist = LinkedList()
print('head:',llist.head)
llist.append(1)
llist.append(2)
llist.delete(3)
llist.display()  # 输出: 1 -> 2 -> 3