#!/usr/bin/env python3
import sys 

param = sys.argv[1:]

for word in param:
	if word.find("ism")== len(word) - 3:
		continue
	else:
		print(word + "ism") 
