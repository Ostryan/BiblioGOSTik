from urllib.parse import quote_plus
import numpy as np


def manage_query():
    
    print("количество источников:")
    size = int(input())
    queries = np.empty(size, dtype='object')

    print("источники:")
    for i in range(size):
        queries[i] = input()
        queries[i] = quote_plus(queries[i])
        
    return queries