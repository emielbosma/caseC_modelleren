#!/usr/bin/env python3

"""
Module containing all general functionalities
"""

__author__ = "Emiel Bosma", "Maartje van der Hulst"

import sys

def read_text_file(filename):
    """
    opens .txt file and returns contents of the file
    """
    with open(filename, "r") as openfile:
        content = openfile.read()

    return content


def main(args):
    "main function executing from commandline"
    if args[1].endswith(".txt"):
        filename = args[1]
    
    text_content = read_text_file(filename)
    
    
    return text_content


if __name__ == "__main__":
    exitcode = main(sys.argv)
    sys.exit(exitcode)