#!/usr/bin/env python3

table =0
while table<= 10 :
    mult =0
    row = []
    while mult <=10:
        row.append(str(table * mult))
        mult +=1

    print(f"Table of {table}: " + " ".join(row))
    table += 1