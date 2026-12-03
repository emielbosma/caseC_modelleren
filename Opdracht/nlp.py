#!/usr/bin/env python3

"""
Module containing all general functionalities
"""

__author__ = "Emiel Bosma", "Maartje van der Hulst"

import sys
import re
import math
from collections import Counter



def read_text_file(filename):
    """
    opens .txt file and returns contents of the file
    """
    with open(filename, "r", encoding="utf-8") as openfile:
        content = openfile.read()

    return content

def tokenize(text):
    """
    Tokenizes the text into a list of words.
    """
    # Use regex to find words, ignoring punctuation and case
    tokens = re.findall(r'\b\w+\b', text.lower())

    return tokens

def build_vocabulary(documents):
    """
    Creates a shared vocabulary from tokenized documents.
    """
    vocabulary = set()
    for doc in documents:
        vocabulary.update(doc)
    pass
    return sorted(vocabulary)

def encode_documents(documents, vocabulary, encoding):
    """
    Converts tokenized document into numerical.
    """
    document_frequency = Counter()

    for doc in documents:
        document_frequency.update(set(doc))

    total_documents = len(documents)
    encoded_documents = []

    for doc in documents:

def main(args):
    "main function executing from commandline"
    if args[1].endswith(".txt"):
        filename = args[1]
    
    text_content = read_text_file(filename)
    
    
    return text_content


if __name__ == "__main__":
    exitcode = main(sys.argv)
    sys.exit(exitcode)