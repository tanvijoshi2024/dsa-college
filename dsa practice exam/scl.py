class Node:
    def __init__(self, val):
        self.data=val
        self.head=None

class linkedList:
    def __init__(self):
        self.head=None
    def append(self, new_node):
        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while(temp.next!=self.head):
                temp=temp.next
            temp.next=new_node
        new_node.next=self.head

    def insert(self,new_node, pos):
        if pos==1:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next
            new_node.next=self.head
            self.next=new_node
            temp.next=self.head
        else:
            temp=self.head
            p=1
            while(p!=pos-1 and temp.next!=self.head):
                temp=temp.next
                p+=1
        new_node.next=temp.next
        temp.next=new_node

    def delete(self, val):
        temp=self.head
        prev=None
        if temp.data==val:
            while temp.next!=self.head:
                temp=temp.next
            self.head=self.head.next
            temp.next=self.head
        else:
            while(temp.data!=val):
                prev=temp
                temp=temp.next
                if temp==self.head:
                    print("value not present")
                    return
            prev.next=temp.next
            temp=None

    def print(self):
        print()
        print("list elements:")
        temp=self.head
        while(True):
            print(temp.data,end=" ")
            temp=temp.next
            if temp==self.head:
                break


list=linkedList()
n1=Node(10)
n2=Node(20)
n3=Node(30)
list.append(n1)
list.append(n2)
list.append(n3)
list.append(Node(40))
list.print()
print("\ninsert")

list.insert(Node(67),2)
list.print()
print("\ndelete")
list.delete(20)
list.print()