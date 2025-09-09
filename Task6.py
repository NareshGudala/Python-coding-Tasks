# check to find the prime number or not

'''
prime numbers are a positive integer thats greater than 1 that also have no other factors except for 1 and numberitself. 
for example, the number 5 is a prime number,
while the number 6 isnt (since 2 x 3 is equal to 6)

'''
def prime(number):
    if number>1:        #6>1
        for num in  range(2,number):    #2,3,4,5
            if number%num==0:           #6%2==0   
                return "not a prime"
        return "prime"
    return "not a prime"
print(prime(5))
