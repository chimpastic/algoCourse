class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self,value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1
    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next

    def append(self,value):
        temp = Node(value)
        if self.head is None:
            self.head = temp
            self.tail = temp
            
        else:
            self.tail.next = temp
            self.tail = temp
        self.length +=1
        return True

    def pop(self):
        if self.head is None:
            return None
        elif self.head == self.tail:
            temp = self.head
            self.head = None
            self.tail = None
            self.length-=1
            return temp.value
        else:
            pre = self.head
            temp = self.head
            while temp.next is not None:
                pre = temp
                temp = temp.next

            self.tail = pre
            self.tail.next = None
            self.length-=1
            return temp.value


    def prepend(self,value):
        temp=Node(value)
        if self.head==None:
            self.head = temp
            self.tail = temp

        else:
            temp.next = self.head
            self.head = temp
        self.length +=1
        return True

    def popfirst(self):
        if self.head == None:
            return None
        elif self.head==self.tail:
            self.head=None
            self.tail=None
            
        else:
            temp = self.head
            self.head = self.head.next
            temp.text = None
        self.length-=1
            
    def get(self,index)->int:
        if index>=self.length:
            return None
        temp = self.head
        for i in range(index):
            temp = temp.next
        return temp.value


ll = LinkedList(8)
ll.print_list()

ll.append(10)
ll.append(12)
ll.print_list()
ll.prepend(45)
print("------------")
ll.print_list()  
ll.popfirst()
print("------------")
ll.print_list()

print(ll.get(3))
print(ll.length)
