#!/usr/bin/python3
def add_tuple(tuple_a=(), tuple_b=()):
    new = []
    if len(tuple_a) == 2 and len(tuple_b) == 2:
        new.append(tuple_b[0] + tuple_a[0])
        new.append(tuple_b[1] + tuple_a[1])
    elif len(tuple_b) == 2 and len(tuple_a) == 1:
        new.append(tuple_b[0] + tuple_a[0])
        new.append(tuple_b[1] + 0)
    elif len(tuple_a) == 2 and len(tuple_b) == 1:
        new.append(tuple_b[0] + tuple_a[0])
        new.append(tuple_a[1] + 0)
    else:
        new.append(0)
        new.append(tuple_b[0] + tuple_a[0])
    return tuple(new)
