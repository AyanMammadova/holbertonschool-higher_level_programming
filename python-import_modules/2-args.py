#!/usr/bin/python3
from sys import argv

if __name__ == "__main__":
    leng = len(argv)-1
    if leng > 1:
        print(f"{leng} arguments")
    else:
        print(f"{leng} argument")
    for i in range(1, leng):
        print(f"{i} : {argv[i-1]} ")
