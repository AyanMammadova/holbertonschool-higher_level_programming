#!/usr/bin/python3
for i in range(0, 10):
    for j in range(0, 10):
        if i != j and i < j:
            print("{}{}".format(i, j), end="\n" if j == 9 and i == 8 else ", ")
