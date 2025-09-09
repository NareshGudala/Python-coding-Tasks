# How to add two lists using map and lambda in python

# a = [1,2,3,4]
# b = [5,6,7,8]
# c = a + b
# print(c)

l1 = [1,2,3,4]
l2 = [5,6,7,8]
print("original list")
print(l1)
print(l2)
result = map(lambda x,y:x+y,l1,l2)
print("result")
print(list(result))