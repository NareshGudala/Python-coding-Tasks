# check if the first and last number of a list is the same

num = [10,151,16,45,10]
def first(num):
    first = num[0]
    second = num[-1]
    if first==second:
        return True
    else:
        return False
print(first(num)) 