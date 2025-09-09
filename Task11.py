# how to remove punctuations from a string in python
punctuations = "''''!@#$%^&*()_+=,."
str = input("Enter the string:")

new_str=""
for c in str:
    if c not in punctuations:
        new_str+=c
print(new_str)

