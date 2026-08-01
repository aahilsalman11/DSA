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

decimal_number = int(input("Enter a decimal number: "))
stack1 = Stack()

def decimal_to_binary(decimal_number):
     while decimal_number > 0:
          remainder = decimal_number % 2
          stack1.push(str(remainder))
          decimal_number = decimal_number // 2
     binary_code = ""
     while not stack1.is_empty():
          binary_code = binary_code + stack1.pop()
     print(binary_code)
decimal_to_binary(decimal_number)

