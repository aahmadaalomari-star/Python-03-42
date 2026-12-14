#!/usr/bin/env python
import sys
sys.stdout.reconfigure(newline="\n", line_buffering=True)

print("Enter a number less than 25")
try:
    number = int(input())
except ValueError:
    print("Error")
    sys.exit(1)

if number > 25:
    print("Error")
else:
    while number <= 25:
        print(f"Inside the loop, my variable is {number}")
        number += 1