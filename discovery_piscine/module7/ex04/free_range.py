#!/usr/bin/env python3

import sys

if len(sys.argv) != 3:
    print("none")
else:
  n1 = int(sys.argv[1])
  n2= int(sys.argv[2])
  if n1 >= n2:
    print("none")
  else:
   print(list(range(n1,n2+1)))
        
