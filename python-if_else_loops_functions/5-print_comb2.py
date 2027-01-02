#!/usr/bin/python3
for i in range(0, 100):
    is_last = 99 == i
    print("{}".format(f"{i:02d}"), end=" " if is_last else ", ")
