# Python program to check if a string is palindrome or not
# input : MADAM,  MOM
# output : MADAM, MOM

def ispalindrome(s):    # function defination and parameter
    return s==s[::-1]   # MoM

s = "MOM"   # string
ans = ispalindrome(s)   #function call

if ans:
    print("This is palindrome")   
else:
    print("Not a palindrome")     


