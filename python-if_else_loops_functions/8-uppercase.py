#!/usr/bin/python3
def uppercase(text):
    upper = ""
    for c in text:
        if 97 <= ord(c) <= 122:
            upper = upper + chr(ord(c) - 32)
        else:
            upper = upper + c
    print("{}".format(upper))
