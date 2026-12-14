#!/usr/bin/env python
import sys
sys.stdout.reconfigure(newline="\n", line_buffering=True)

text = input("What you gotta say? : ")
while True:
    if text == "STOP":
        break
    text = input("I got that! Anything else? : ")