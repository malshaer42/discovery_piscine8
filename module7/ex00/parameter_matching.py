#!/usr/bin/env python3
import sys

param = sys.argv

if len(param) == 2:
	Comparison_Word = input("What was the parameter? ")
	if param[1] == Comparison_Word:
		print("Good job!")
	else:
		print("Nope, sorry...")
else:
	print("none")

