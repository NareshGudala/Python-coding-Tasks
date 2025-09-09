# Python program of recursion list sum

# def recursive(data_list):
#     total=0
#     for ele in data_list:
#         if type(ele)==type([]):
#             total=total+recursive(ele)
#         else:
#             total=total+ele
#         return total
# print(recursive([1,2,[13,15],[20,15]]))

def recu(list):
    total=0
    for n in list:
        total = total+n
    return total
print(recu([1,2,5,5]))



    
     
        