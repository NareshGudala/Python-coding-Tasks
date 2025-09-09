# Python program for multiplication tables

n = int(input("Enter the n:"))
m = int(input("Enter the m:"))
for i in range(n):
    for j in range(m+1):
        print(i,"*",j,"=",i*j)
    print()


# num = int(input("Enter the num:"))
# for i in range(1,11):
#     print(num,"*",i,"=",num*i)