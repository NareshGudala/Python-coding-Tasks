# python program td Access Index of a list using for loop
# start the indexing with non zero value

'''
output/Runtime Test Cases:

 1 21 
 2 13
 3 17
 4 20

'''

# list = int(input("Enter the numbers:"))

 
list = [12,13,17,20]
for i,val in enumerate(list,start=1):
    print(i,val)
     