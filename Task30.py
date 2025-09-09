# Count the occurance of each word in a given sentence

def word(str):
    counts= dict()
    words = str.split()

    # Str--> list

    for word in words:
        if word in counts:
            counts[word] +=1
        else:
            counts[word] = 1
    return counts
print(word("Hi Welcome to Hyberabad and kphb"))