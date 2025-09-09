# Python program to solve the fibonacci sequence using recursion

def fib(n):
    if n==1 or n==2:
        return 1
    #(n-1)+(n-2) ==> (9-1)+(9-2) ==> 8+7=15
    else:
        return(fib(n-1) + fib(n-2))
print(fib(9))