# Python program to find the Largest number

a = int(input("Enter the 1st number:"))
b = int(input("Enter the 2nd number:"))
c = int(input("Enter the 3rd number:"))
if a>b and a>c:
    print("1st number is larger")
elif b>a and b>c:
    print("2nd number is larger")
else:
    print("3rd number is larger")        

n = [a,b,c] 
print(max(n))   