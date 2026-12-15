 #numLists = [4, 5, 1, -2, 7, 23]

#def oddCOunt(nums):
   # for i in nums:
    #    if i % 2 == 1:
     #       result = i % 2 == 1
     #   return result
   # return oddCOunt

#oddCOunt(nums)

#dont use the same name variables

#x = 10

#def change():
   # global
   # x = 20
   # y = 20
   # return x + y

#print(change())
#print(x)

#x = 10

#def change():

 #   y = 20
  #  return x + y
#print(change())
#print(x)


def a():
    print("A")
    b(10)
    return 10

def b(num):
    print("B, num")
    res = c()
    return res

def c():
    print("C")
    return 100

print(a())