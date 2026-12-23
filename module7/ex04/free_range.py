#!/usr/bin/env python3
import sys

param = sys.argv[1:]

if len(param) != 2:
    print("none")
else:
    first = int(param[0])
    second = int(param[1])

    if first >= second:
        print("The first number is larger than or equal to the second. Try again, using smaller first number.")
    else:
        numbers = list(range(first, second + 1))
        print(numbers)
