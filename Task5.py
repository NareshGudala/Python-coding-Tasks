# Python program  to find string permutations

def get_permutation(string,i=0):  # ('run',0)
    if i==len(string):            # 0==3
        print("".join(string))
    for j in range(i,len(string)):  # 0,3
        words = [c for c in string] # ['r','u','n']
        words[i],words[j]=words[j],words[i]     #a,b=b,a
        # words[0],words[0]=words[0],words[0]
        # words[1],words[1]=words[1],words[1]
        # words[2],words[2]=words[2],words[2]
        get_permutation(words,i+1)
get_permutation('Naresh')            