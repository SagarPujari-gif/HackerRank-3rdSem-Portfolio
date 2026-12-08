#!/bin/python3
"""
Problem: Diagonal Difference
Platform: HackerRank (Algorithms -> Warmup)
Time Complexity: O(N) - Single pass over N rows of the square matrix
Space Complexity: O(1) - Constant auxiliary space for diagonal sum accumulators
"""

import os

def diagonalDifference(arr):
    n = len(arr)
    primary_sum = 0
    secondary_sum = 0

    # Traverse the matrix once to accumulate both primary and secondary diagonals
    for i in range(n):
        primary_sum += arr[i][i]
        secondary_sum += arr[i][n - 1 - i]

    return abs(primary_sum - secondary_sum)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    n = int(input().strip())
    arr = []
    for _ in range(n):
        arr.append(list(map(int, input().rstrip().split())))
    result = diagonalDifference(arr)
    fptr.write(str(result) + '\n')
    fptr.close()
