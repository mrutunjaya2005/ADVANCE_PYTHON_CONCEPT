# SINGLY LINKED LIST
# CREATION SINGLY LINKED LIST AND PERFORM OPERATION
'''class Node:
    def __init__(self,data,next=None):
        self.data = data
        self.next = next
class LinkedList:
    def __init__(self,head=None):
        self.head = head

    # INSERT AT BEGINING CODE
    def insertAtBegining(self,value):
        temp = Node(value)
        temp.next = self.head
        self.head = temp

    # INSERT AT MIDDLE CODE
    def insertAtMid(self,value,x):
        temp = Node(value)
        t1 = self.head
        while(t1.next!= None):
            if(t1.data == x):
                temp.next = t1.next
                t1.next = temp
                return
            else:
                t1 = t1.next

    # INSERT AT END CODE
    def insertAtEnd(self,value):
        temp = Node(value)
        if(self.head != None):
            t1 = self.head
            while(t1.next != None):
                t1 = t1.next
            t1.next = temp
        else:
            self.head = temp
    def printList(self):
        t1 = self.head
        while(t1!= None):
            print(t1.data)
            t1 = t1.next
    # DELETE ELEMENT
    def deleteElement(self,value):
        t1 = self.head
        prev = t1
        if(t1.data == value):
            self.head = t1.next
        while(t1.next != None):
            if(t1.data == value):
                prev.next = t1.next
                break
            else:
                prev = t1
                t1 = t1.next
        if(t1.data == value):
            prev.next = None
# obj = LinkedList()
# obj.insertAtBegining(100)
# obj.insertAtEnd(10)
# obj.insertAtEnd(20)
# obj.insertAtEnd(30)
# obj.insertAtEnd(40)
# obj.insertAtEnd(50)
# obj.insertAtMid(450,30)
# obj.deleteElement(10)
# obj.deleteElement(20)
# obj.deleteElement(30)
# obj.printList()
'''