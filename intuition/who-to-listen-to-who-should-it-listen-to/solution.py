import numpy as np

def listen(query, keys):
    # query: what "it" is looking for, [animal, place]
    # keys: one row per word, what each word is, [animal, place]
    # return one share per word: how much "it" listens to it
    a = np.dot(keys,query)
    a = np.exp(a)
    return a/np.sum(a)
