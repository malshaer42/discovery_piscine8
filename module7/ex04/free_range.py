#!/usr/bin/env python3
import sys 

param =sys.argv[1:]

if len(param) == 2:
	param[1] =int(param[1])+1
	numbers = list(range(int(param[0]),int(param[1])))
	print(numbers)
else:
	print("none")
