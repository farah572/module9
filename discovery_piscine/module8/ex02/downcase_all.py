#!/usr/bin/env python3

import sys 

def downcase_it(str):
    return str.lower()


param =sys.argv[1:]
if not param:
    print("none")
else:
    for arg in param:
        print(downcase_it(arg))