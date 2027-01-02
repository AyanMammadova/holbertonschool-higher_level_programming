#!/usr/bin/python3
def multiple_returns(sentence):
    leng = len(sentence)
    list = []
    if leng == 0:
        return None
    else:
        list.append(leng)
        list.append(sentence[0])
    return tuple(list)
