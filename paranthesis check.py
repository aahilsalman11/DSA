expression = input("Enter an expression: ")

def check_parenthesis(expression):
    stack = []
    for character in expression:
        if character == "(" or character == "{" or character == "[":
            stack.append(character)
        
        elif character == ")" or character == "}" or character == "]":
            top = stack[-1]
            if top == "(" and character == ")" or top == "{" and character == "}" or top == "[" and character == "]":
                stack.pop()
            else:
                return False
    if len(stack) == 0:
        return True
    return False

status = check_parenthesis(expression)
print(status)
                