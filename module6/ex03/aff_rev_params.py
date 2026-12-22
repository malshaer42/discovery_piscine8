#!/usr/bin/env python3
import sys

param = sys.argv[1:]

if len(param) <= 1:
	print("none")
else:
	for arg in param[::-1]:
		print(arg)
