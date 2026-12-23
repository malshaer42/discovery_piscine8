#!/usr/bin/env python3
import sys 

param =sys.argv[1:]

param[1] =int(param[1])+1
param[0] =int(param[0])

if param[0] > param[1]:
	print("The first Number is larger than the second.Try again, using so that the first number is smaller than the second, Like 1 and 10.")
else: 
	if len(param) == 2:
		numbers = list(range(param[0],param[1]))
		print(numbers)
	else:
		print("none")
