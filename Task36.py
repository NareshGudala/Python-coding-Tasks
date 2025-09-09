# Python program to triple all numbers of a given list of integers. 
# Using python map.

num = (1,2,3,4,5,8)
res = map(lambda x:x+x+x,num)
print(list(res))