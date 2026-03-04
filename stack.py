def is_empty(stack):
    return len(stack) == 0

def push(stack, element): 
    stack.append(element)

def pop(stack):
    if not is_empty(stack):
      index = len(stack) - 1    
      tmp = stack[index]
      del stack[index]
      return tmp
    else:
        return None

def top(stack):  
    if not is_empty(stack):  
      index = len(stack) - 1        
      return stack[index] 
    else:
        return None 
  
def size(stack):
    return len(stack)


stack = []

#Print the stack - expected output: []
print("Stack: " + str(stack))

#Pushing an element onto the stack
print("Pushing element: \"Hello\"");
push(stack, "Hello")

#Print the stack - expected output: ['Hello']
print("Stack: " + str(stack))

#Check if the stack is empty
print("Empty?: " + str(is_empty(stack)))

#Pushing an element onto the stack
print("Pushing element: 5");
push(stack, 5)
push(stack, 6)
push(stack, 7)
pop(stack)
pop(stack)


#Print the stack - expected output: ['Hello', 5]
print("Stack: " + str(stack))

