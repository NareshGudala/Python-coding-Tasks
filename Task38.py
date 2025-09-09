# Python function that accepts a string and calculate the number of upper case latters and lower case letters.

# str = "Hi Welcome To Hyberabad"
# print(str.upper)

def string_test(s):
    d = {'Upper_case':0,'Lower_case':0}
    for i in s:
        if i.isupper():
            d['Upper_case']+=1
        elif i.islower():
            d['Lower_case']+=1
        else:
            pass
    print("Upper case letters:",d['Upper_case'])
    print("lower case letters:",d["Lower_case"])
string_test("Hi Welcome To Hyberabad")