from random import shuffle
# example strings
a = "I need a job"
b = "I love my girlfriend she is the best"

# user_input = input("enter a message: ")

# 1: Shingling
def shingle(text: str, k: int):
    shingle_set = []
    for i in range(len(text) - k + 1): # -k+1 to account for null
        shingle_set.append(text[i : (i + k)]) # to eliminate double counting
    return set(shingle_set)

set_a = shingle(a, 2)
set_b = shingle(b, 2)
print(set_a)
print(set_b)

# 2: define vocab
vocab = set_a.union(set_b)

# 3: Created Zero Vectors and 1hot
a_1hot = [1 if x in set_a else  0 for x in vocab]
b_1hot = [1 if x in set_b else 0 for x in vocab]

#print(a_1hot)
#print(b_1hot)

# 4 mini hash to get signature
def miniHash(vocab: set, target: set, k: int):
    # ultimately returns the signature set
    signature = []

    # k determines how many signatures there are
    for i in range(k):

        # generate a list of integers from 1 to the size of the vocab
        hashList = list(range(1, len(vocab) + 1))
        shuffle(hashList)  # shuffle this so that it is randomized

        # if we found the closest match, then append to signature set
        for i in range(1, len(vocab) + 1):
            index = hashList.index(i)
            if target[index] == 1:
                signature.append(i)
                break

    return set(signature)