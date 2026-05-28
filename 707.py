class ListNode:
    def __init__(self, val=0, next = None):
        self.val = val
        self.next = next

###hahahahahah
class MyLinkedList:

    def __init__(self):
        self.dummy_head = ListNode()
        self.size = 0


    # def get(self, index: int) -> int:
    #     if index < 0 or index >= self.size:
    #         return -1
    #     current = self.dummy_head.next
    #     current_idx = 0
    #     while True:
    #         if current_idx == index:
    #             break
    #         current = current.next
    #         current_idx += 1
    #     return current.val
    def get(self, index: int) -> int:
        if index < 0 or index >=  self.size:
            return -1
        current = self.dummy_head
        for i in range(index + 1):
            current = current.next
        return current.val

    def addAtHead(self, val: int) -> None:
        # 插入节点时要先连上后面的，在连前面的，不然后面的就都丢了
        new_node = ListNode(val, next = self.dummy_head.next)
        self.dummy_head.next = new_node
        self.size += 1
        
    def addAtTail(self, val: int) -> None:
        current_idx = 0
        current = self.dummy_head
        new_node = ListNode(val, next = None)
        while current.next:
            current = current.next
        current.next = new_node
        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return
        new_node = ListNode(val, next = None)
        current = self.dummy_head
        current_idx = 0
        while True:
            if current_idx == index :
                break
            current_idx += 1
            current = current.next
        # if index <= self.size:
            new_node.next = current.next
            current.next = new_node
            self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        current = self.dummy_head
        current_idx = 0
        while True:
            if current_idx == index :
                break
            current_idx += 1
            current = current.next
        current.next = current.next.next
        self.size -= 1

    def printLinkedList(self) -> None:
        result = []
        current = self.dummy_head.next  # 从真实头节点开始
        while current:
            result.append(str(current.val))
            current = current.next
        print("->".join(result) if result else "链表为空")
        


# Your MyLinkedList object will be instantiated and called as such:
obj = MyLinkedList()

obj.addAtHead(1)
obj.printLinkedList()
obj.addAtTail(3)
obj.printLinkedList()
obj.addAtIndex(1, 2)
obj.printLinkedList()

param_1 = obj.get(1)
print(param_1)
obj.deleteAtIndex(1)
param_2 = obj.get(1)
print(param_2)