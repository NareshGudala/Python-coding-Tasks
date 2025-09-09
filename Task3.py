# Python program to find the number is leap year or not
'''
4 years kii one time
it's divible by 4 and divible by 100 but not 0, and it's divible by 400
'''
n = int(input("Enter the year:"))
if ((n%4==0) and (n%100!=0)) or (n%400==0):
    print("This is leap year")
else:
    print("This not a leap year")    