# Pyhton program to calculate the length of string

leng = "Hi Welcome To Hyberabad!"
def string_len(str1):
    count=0
    for char in str1:
        count+=1
    return count
print(string_len(leng))

# print(len(leng))