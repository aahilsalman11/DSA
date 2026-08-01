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

original_string = input("Enter a text to reverse: ")
stack1 = Stack()

for i in original_string:
     stack1.push(i)
print(stack1.stack)

reversed_string = ""
while not stack1.is_empty():
     reversed_string = reversed_string + stack1.pop()
print(reversed_string)

if original_string == reversed_string:
     print("The given string is a palindrome.")
else:
     print("The given string is not a palindrome.")
