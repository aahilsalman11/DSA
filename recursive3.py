def reverse_text(text):
    global result
    if len(text) == 0:
        return result
    else:
        result = result + text[-1]
        return reverse_text(text[:-1])

text = input("Enter a text: ")
result = ""
print(reverse_text(text))
