#!/usr/bin/env python3
import sys

param = sys.argv

if len(param) > 1:
	print(f"parameters: {len(param)-1}")
	for p in param[1:]:
		print(f"{p}: {len(p)}")
else:
	print("none")
