# In python How to Transpose in matrices

x = [[12,32],
     [45,65],
     [47,36]]
result = [[0,0,0],
          [0,0,0]]

#using numpy 

# import numpy as np
# s = np.transpose(x)
# print(s)


for i in range(len(x)):
    for j in range(len(x[0])):
        result[j][i]=x[i][j]
for r in result:
    print(r)