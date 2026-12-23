#!/usr/bin/env python3
import sys 

param = sys.argv

if len(param) == 2:
	if "z" in  param[1] :
		for p in param[1]:
			if p == "z" :
				print("z", end = "")
			else:
				continue
		if "z" in  param[1]:
			print() 
	else:
		print("none")
else:
	print("none")

