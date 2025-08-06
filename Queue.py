class Node:
    
    def __init__(self, value):
        self.data = value
        self.next = None
    
class Queue:
    
    def __init__(self):
        self.front = None
        self.rear = None
        self.n = 0
        
    def enqueue(self, value):
        
        new_node = Node(value)
        
        if self.rear == None:
            
            self.rear = new_node
            self.front = self.rear
            self.n += 1
            
        else:
            
            self.rear.next = new_node
            self.rear = new_node
            self.n += 1
            
    def dequeue(self):
        
        if self.front == None:
            print("Queue is empty")
            return
        
        else:
            self.front = self.front.next
            self.n -=1
            
    def __str__(self):
        
        curr = self.front
        result = ''
        
        while curr != None:
            result = result + str(curr.data) + ' '
            curr = curr.next
            
            
        return result[:-1]
    
    def __len__(self):
        return self.n
    
    def isempty(self):
        return self.front == None
    
    def front_value(self):
        if self.front == None:
            print("Queue is empty")
            return
        
        else:
            return self.front.data
        
    def rear_value(self):
        if self.rear == None:
            print("Queue is empty")
            return
        
        else:
            return self.rear.data
        
if __name__ == "__main__":
    
    q = Queue()
    
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    q.enqueue(4)
    
    print(len(q))
    print(q.isempty())
    print(q.front_value())
    print(q.rear_value())
    print(q)
        
    