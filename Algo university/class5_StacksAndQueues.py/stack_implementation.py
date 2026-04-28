stack = []

stack.append(5)
stack.append(6)
print(stack)
while(len(stack)!=0):
    print(stack[-1])
    print(stack.pop())

stack.append(55)
p = stack.pop()
print(p)