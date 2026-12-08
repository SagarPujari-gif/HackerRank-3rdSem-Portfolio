#!/bin/python3
"""
Problem: Time Conversion
Platform: HackerRank (Algorithms -> Warmup)
Time Complexity: O(1) - Fixed 10-character input string slicing and formatting
Space Complexity: O(1) - Fixed-size output string
"""

import os

def timeConversion(s):
    period = s[-2:]        # Extract 'AM' or 'PM'
    hours = int(s[:2])     # Extract hour component
    minutes_seconds = s[2:-2]

    # Convert 12-hour clock to 24-hour military format
    if period == "AM":
        if hours == 12:
            hours = 0
    else:
        if hours != 12:
            hours += 12

    return f"{hours:02d}{minutes_seconds}"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    s = input()
    result = timeConversion(s)
    fptr.write(result + '\n')
    fptr.close()
