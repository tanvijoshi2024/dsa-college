class Node:
    def __init__(self, val):
        self.data=val
        self.next=None

class linkedList:
    def __init__(self):
        self.head=None
    def append (self,new_node):
        if self.head == None:
            self.head=new_node
        else:
            temp=self.head
            while (temp.next):
                temp=temp.next
            temp.next=new_node
    def insert(self, new_node, pos):
        if pos==1:
            new_node.next=self.head
            self.head=new_node
        else:
            p=1
            temp=self.head
            while(p!=pos-1):
                temp=temp.next
                p+=1
            new_node.next=temp.next
            temp.next=new_node

    def delete(self, val):
        temp=self.head
        prev=None
        if temp and temp.data == val:
            self.head=self.head.next
            temp=None
            return
        while(temp.data != val and temp):
            prev=temp
            temp=temp.next
        if temp==None:
            print("values not in list")
            return
        prev.next=temp.next
        temp=None
    


    def print(self):
        temp=self.head
        while temp:
            print(temp.data)
            temp=temp.next
       

list=linkedList()
n1=Node(10) 
n2=Node(20)
n3=Node(30)
list.append(n1)
list.append(n2)
list.append(n3)
list.append(Node(40))
list.append(Node(50))
print("append")
list.print()
list.insert(Node(45),2)
print("insert")
list.print()
list.delete(20)
print("delete")
list.print()
