from random import shuffle

from sqlalchemy.dialects.postgresql import array

# example strings
a = "I need a job and an internship so I can get money"
b = "I love my girlfriend she is the best"
c = "a "

# user_input = input("enter a message: ")

# 1: Shingling
def shingle(text: str, k: int):
    shingle_set = []
    for i in range(len(text) - k + 1): # -k+1 to account for null
        shingle_set.append(text[i : (i + k)]) # to eliminate double counting
    return set(shingle_set)

set_a = shingle(a, 2)
set_b = shingle(b, 2)
set_c = shingle(c, 2)
#print(set_a)
#print(set_b)

# 2: define vocab
vocab = set_a.union(set_b)
vocab = vocab.union(set_c)

# 3: 1hot
a_1hot = [1 if x in set_a else  0 for x in vocab]
b_1hot = [1 if x in set_b else 0 for x in vocab]
c_1hot = [1 if x in set_c else 0 for x in vocab]


#print(a_1hot)
#print(b_1hot)

# 4 mini hash to get signature
# to get the signature we must:
# 1: generate randomized arrays with numbers from 1-size of the vocab list
# 2: compare the randomized arrays against a 1 hot to find the first index of the array with a 1
# generating randomized hashing sets
def generate_min_hash_set(size: int):
    hash_list = list(range(1, size+1))
    shuffle(hash_list)
    return hash_list

# generate an array of size k full of randomized min hash sets
def build_min_hash_array(vocab_size:int, k:int):
    hash_array = []
    for i in range(k):
        min_hash_set = generate_min_hash_set(vocab_size)
        hash_array.append(min_hash_set)
    return hash_array

min_hash_array = build_min_hash_array(len(vocab), 7) # this array should stay constant and not be randomized again

# generates a signature for the LSH
def generate_signature(vocab_size:int, hash_array:array, target:array):

    signature = [] # this will store the signatures, it should be of size k
    for hash_vector in hash_array:
        for i in range(1, len(hash_vector)+1):
            idx = hash_vector.index(i)
            if target[idx] == 1:
                signature.append(i)
                break # 1 hashing vector will only produce 1 signature, break when the first one is found

    return signature



sig1 = generate_signature(len(vocab), min_hash_array, a_1hot)
sig2 = generate_signature(len(vocab), min_hash_array, b_1hot)
sig3 = generate_signature(len(vocab), min_hash_array, c_1hot)
# print(sig1,"\n",sig2, "\n",sig3)

"""
The LSH function it self seperates signature data into a multi step filter braket: 
1: Each signature is divided into B number of sub vectors 
2: Each sub vector is put through a hash function (this hash function has to be consistent for other signatures' sub vectors)
3: Compare each values and see where they are paired, thoes paired tgt are called candidate pairs 
"""
def generate_sub_vector(vector:array, b:int): # b is how many subvectors you want to generate
    sub_vector = []
