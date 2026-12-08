#!/bin/python3
"""
Problem: Compare the Triplets
Platform: HackerRank (Algorithms -> Warmup)
Time Complexity: O(1) - Always compares exactly 3 rating categories
Space Complexity: O(1) - Returns a fixed 2-element score list
"""

import os

def compareTriplets(a, b):
    alice_score = 0
    bob_score = 0

    # Compare corresponding elements of both triplets
    for score_a, score_b in zip(a, b):
        if score_a > score_b:
            alice_score += 1
        elif score_b > score_a:
            bob_score += 1

    return [alice_score, bob_score]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    a = list(map(int, input().rstrip().split()))
    b = list(map(int, input().rstrip().split()))
    result = compareTriplets(a, b)
    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')
    fptr.close()
