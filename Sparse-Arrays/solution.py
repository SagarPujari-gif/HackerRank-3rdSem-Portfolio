#!/bin/python3
"""
Problem: Sparse Arrays
Platform: HackerRank (Data Structures -> Arrays)
Time Complexity: O(N + Q) - Builds frequency hash map in O(N) and answers Q queries in O(1) average time
Space Complexity: O(N) - Stores frequency counts for unique input strings
"""

import os
from collections import Counter

def matchingStrings(stringList, queries):
    # Pre-compute frequency of each string in O(N) time using a hash map
    frequency_map = Counter(stringList)
    
    # Look up each query string in O(1) expected time
    return [frequency_map[q] for q in queries]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    stringList_count = int(input().strip())
    stringList = []
    for _ in range(stringList_count):
        stringList_item = input()
        stringList.append(stringList_item)
    queries_count = int(input().strip())
    queries = []
    for _ in range(queries_count):
        queries_item = input()
        queries.append(queries_item)
    res = matchingStrings(stringList, queries)
    fptr.write('\n'.join(map(str, res)))
    fptr.write('\n')
    fptr.close()
