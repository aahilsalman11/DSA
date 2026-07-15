class Stack:
    def __init__(self):
          self.stack = []
    
    def is_empty(self):
         if len(self.stack) == 0:
              return True
         else:
              return False
    
    def push(self, item):
         self.stack.append(item)

    def pop(self):
         if not self.is_empty():
              return self.stack.pop()
         else:
              return "Stack is empty. Cannot pop item."
    
    def size(self):
         return len(self.stack)
    
    def peak(self):
         if self.is_empty():
              return "Stack is empty. Cannot peak item."
         else:
              return self.stack[-1]

s1 = Stack()
s1.push("Hello!")
s1.push("Hola!")
s1.push("Bonjour!")
s1.push("Ciao!")
s1.push("Namaste!")
print(s1.stack)
print(s1.pop())
print(s1.stack)
print(s1.peak())
print(s1.stack)