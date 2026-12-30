#!/usr/bin/python3


def best_score(a_dictionary):
    if len(a_dictionary) > 0:
        values = list(a_dictionary.values())
        max_value = values[0]
        for i in values:
            if i > max_value:
                max_value = i
        for key in a_dictionary:
            if a_dictionary[key] == max_value:
                return key
    else:
        return None
