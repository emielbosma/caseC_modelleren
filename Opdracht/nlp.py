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
    Converts tokenized documents into numerical representations.
    Supports multi-hot, count, frequency and TF-IDF.
    """

    document_frequency = Counter()

    for document in documents:
        document_frequency.update(set(document))

    total_documents = len(documents)
    encoded_documents = []

    for document in documents:

        counts = Counter(document)
        total_tokens = len(document)

        vector = []

        for token in vocabulary:

            count = counts[token]

            if encoding == "multi-hot":
                value = int(count > 0)

            elif encoding == "count":
                value = count

            elif encoding == "frequency":
                value = count / total_tokens if total_tokens else 0

            elif encoding == "tfidf":
                tf = count / total_tokens if total_tokens else 0
                idf = math.log(total_documents / document_frequency[token])
                value = tf * idf

            else:
                raise ValueError(f"Unknown encoding: {encoding}")

            vector.append(value)

        encoded_documents.append(vector)

    return encoded_documents

def main(args):
    """
    Main function executing from commandline.
    """
    if len(args) < 2:
        print("Please provide a filename.")
        return 1

    if args[1].endswith(".txt"):
        filename = args[1]
    else:
        print("Please provide a .txt file.")
        return 1

    text_content = read_text_file(filename)

    return text_content




if __name__ == "__main__":
    exitcode = main(sys.argv)
    sys.exit(exitcode)