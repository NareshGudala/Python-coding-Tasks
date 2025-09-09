# Write a python program to detect the number of local variables declared in a function.

'''
local variable -> inside func
Global variable -> outside func


number of variables in local, we are using           ["function_name.__code__.co_.nlocals"]

'''

def num():
    c=1
    d=2.5
    e="Name"
    t=True
print(num.__code__.co_nlocals)    