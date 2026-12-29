#!/usr/bin/python3
from sys import argv

if __name__ == "__main__":
    leng = len(argv)-1
    if leng > 1:
        print(f"{leng} arguments:")
        for i in range(1, leng):
            print(f"{i} : {argv[i-1]} ")
    elif leng==1:
        print(f"{leng} argument:")
        print(f"{leng} : {argv[1]}")
    else:
        print(f"{leng} arguments.")
    
