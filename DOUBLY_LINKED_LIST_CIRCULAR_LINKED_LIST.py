class Node:
    def __init__(self,value=None):
        self.prev = None
        self.data = value
        self.next = None
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # INSERT AT END CODE
    def insertionAtEnd(self,value):
        temp = Node(value)
        if self.head == None:
            self.head = temp
            return
        t = self.head
        while t.next != None:
            t = t.next
        t.next = temp
        temp.prev = t

    # INSERT AT BEGINING CODE
    def insertAtBegining(self,value):
        temp = Node(value)
        if self.head == None:
            self.head = temp
            return
        temp.next = self.head
        self.head.prev = temp
        self.head = temp

    # INSERT AT MIDDLE CODE
    def insertAtMid(self,value,x):
        t = self.head
        while t.next != None:
            if t.data == x:
                break
            else:
                t = t.next
        temp = Node(value)
        temp.next = t.next
        t.next.prev = temp
        t.next = temp
        temp.prev = t

    # DELETE
    def delete(self,value):
        if self.head == None:
            print("The linked list is empty")
            return
        t = self.head
        if t.data == value:
            self.head = t.next
            self.head.prev = None
            return
        while t.data == value:
            if t.data == value:
                t.prev.next = t.next
                t.next.prev = t.prev
                return
            else:
                t = t.next
        if t.data == value:
            t.prev.next = None
    def atend(self):
        t1 = self.head
        while (t1 != None):
            print(t1.data,end = " <---> ")
            t1 = t1.next
obj = DoublyLinkedList()
obj.insertionAtEnd(10)
obj.insertionAtEnd(20)
obj.insertionAtEnd(30)
obj.insertionAtEnd(40)
obj.insertAtBegining(100)
obj.insertAtMid(50,20)
obj.delete(100)
# obj.delete(50)
# obj.delete(40)
obj.atend()