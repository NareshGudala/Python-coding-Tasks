# How to add Two Matrices using nested loop

x  = [[12,65,36],
      [15,45,78],
      [45,15,18]]

y = [[18,16,10],
     [11,15,21],
     [21,23,14]]

Result = [[0,0,0],
          [0,0,0],
          [0,0,0,]]

for i in range(len(x)):
    for j in range(len(y[0])):
        Result[i][j] = x[i][j] + y[i][j]

for r in Result:
    print(r)