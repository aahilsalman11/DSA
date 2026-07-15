class Queue:
    def __init__(self):
        self.queue = []

    def is_empty(self):
        if len(self.queue) == 0:
            return True
        else:
            return False

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.queue.pop(0)
        else:
            return "Queue is empty."
    
    def size(self):
        return len(self.queue)
    
    def peak(self):
        if self.is_empty():
            return "Queue is empty."
        else:
            return self.queue[0]
    
q1 = Queue()
q1.enqueue("Bob")
q1.enqueue("Alice")
q1.enqueue("Charlie")
q1.enqueue("David")
print(q1.queue)
print(q1.dequeue())
print(q1.queue)
print(q1.peak())
