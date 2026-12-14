#!/usr/bin/env python
import sys
sys.stdout.reconfigure(newline="\n", line_buffering=True)

print("Enter a number")
try:
    number = int(input())
except ValueError:
    print("Please enter a valid number.")
    sys.exit(1)

i = 0
while i <= 9:
    print(f"{i} x {number} = {i * number}")
    i += 1