# Count the occurance of each word in a given sentence
def word_count(str):
    counts = dict()
    words = str.split()
    # str -> list
    for word in words:
        if word in counts:
            counts[word] +=1
        else:
            counts[word] =1
    return counts
print(word_count("hi welcome to kphb"))


