# To find the number is armstrong or not
# without using power function

# 153 = 1^3 + 5^3 + 3^3

n = int(input("Enter the number:"))
s = n
b = len(str(n))
sum1 = 0
while n!=0: # 153
    r=n%10  #153%10=0
    sum1=sum1+(r**b)    #3**3=27     5**3=125    1**3=3
    n=n//10 # 15        # 125+27+3=153
if s==sum1:
    print("armstrong number")
else:
    print("Not a armstrong number")    