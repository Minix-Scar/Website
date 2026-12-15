#a = 3
#b = 5

#def add():
   # a = 10
    #b = 20
    #result = a + b
    #return result

#print(a)
#print(b)
#print(f"the addition of a & b is {add()}")

a = 3
b = 5

def add():
    global a #dont write = at all just variable
    a = 10
    b = 20
    result = a + b
    return result

print(a)
print(b)
print(f"the addition of a & b is {add()}")

def oddCount