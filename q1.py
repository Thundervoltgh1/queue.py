class Queue:
    def __init__(self,size):
        self. queue=[None]* size
        self.front=0 #points to the first element
        self.rear=0  #points to the index where the next element will go
        self.size= size
        self.available= size# free slots left
    def enqueue(self,i):
        if self.available==0:
            print("queue overflow")
        else:
            self.queue[self.rear]=i
            self.rear=(self.rear+1)% self.size#circular queue
            self.available-=1