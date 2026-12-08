#!/bin/python3
"""
Problem: Dynamic Array
Platform: HackerRank (Data Structures -> Arrays)
Time Complexity: O(N + Q) - Initializing N lists takes O(N); processing Q queries takes O(1) amortized each
Space Complexity: O(N + Q) - Stores N dynamic lists and up to Q appended elements/answers
"""

import os

def dynamicArray(n, queries):
    # Initialize n empty dynamic sequences
    arr = [[] for _ in range(n)]
    last_answer = 0
    results = []

    for q_type, x, y in queries:
        # Compute sequence index using bitwise XOR with last_answer
        idx = (x ^ last_answer) % n
        if q_type == 1:
            arr[idx].append(y)
        elif q_type == 2:
            last_answer = arr[idx][y % len(arr[idx])]
            results.append(last_answer)

    return results

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    first_multiple_input = input().rstrip().split()
    n = int(first_multiple_input[0])
    q = int(first_multiple_input[1])
    queries = []
    for _ in range(q):
        queries.append(list(map(int, input().rstrip().split())))
    result = dynamicArray(n, queries)
    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')
    fptr.close()
