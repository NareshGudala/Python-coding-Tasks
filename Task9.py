# Python function sum of all list

def sum(num):
    total=0     #local variable
    for x in num:   # [1,2,3,4]
        total+=x    #total=total+x
    return total
print(sum([1,2,3,4]))    # function call


s = [1,2,3,4]
print(sum(s))