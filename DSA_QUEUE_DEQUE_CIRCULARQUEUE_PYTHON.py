# QUEUE FIRST IN FIRST OUT(FIFO)
'''class  Queue:
    def __init__(self):
        self.items = []
    def isEmpty(self):
        return len(self.items) == 0

    # INSERT
    def insert(self, value):
        self.items.append(value)

    # DELETE
    def delete(self):
        if self.isEmpty():
            raise Exception("Queue is empty")
        else:
            return self.items.pop(0)

que = Queue()
que.insert(50)
que.insert(100)
que.insert(200)
que.insert(300)
print(que.delete())
print(que.delete())
print(que.delete())
'''


# DEQUE FIRST IN FIRST OUT(FIFO)
'''class Deque:
    def __init__(self):
        self.items = []
    def isEmpty(self):
        return len(self.items) == 0

    # INSERT
    def insert(self, value):
            self.items.append(value)

    # DELETE
    def delete(self):
            if self.isEmpty():
                raise Exception("Queue is empty")
            else:
                return self.items.pop(0)
    def insertAtfront(self,value):
        self.items.insert(0,value)
    def deleteAtend(self):
        if self.isEmpty():
            raise Exception("Queue is empty")
        else:
            return self.items.pop(0)
de = Deque()
de.insertAtfront(20)
de.insertAtfront(30)
de.insertAtfront(40)
de.insertAtfront(50)
print(de.deleteAtend())
print(de.deleteAtend())
de.deleteAtend()
de.deleteAtend()
'''
