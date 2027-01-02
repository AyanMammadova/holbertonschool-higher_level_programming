#!/usr/bin/python3
def multiple_returns(sentence):
    leng = len(sentence)
    list = []
    if leng == 0:
        list.append(0)
        list.append(None)
    else:
        list.append(leng)
        list.append(sentence[0])
    return tuple(list)
