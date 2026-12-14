#!/usr/bin/env python3

"""
Byte pair tokenisatie
"""

__author__ = "Maartje van der Hulst"

import argparse
import json
from pathlib import Path


from nlp import read_text_file, tokenize, build_vocabulary, encode_documents

def get_word_frequencies(corpus):

    word_frequency = {}
    for word in corpus:
        if word not in word_frequency.keys():
            word_frequency[word] = 1
        else:
            word_frequency[word] += 1

    return word_frequency

def get_vocabulary(corpus):
    vocab = []
    for word in corpus:
        for letter in word:
            if letter not in vocab:
                vocab.append(letter)
    vocab.sort()
    return vocab

def make_corpus_split(word_frequency):
    corpus_split = {word: [letter for letter in word] for word in word_frequency.keys()}

    return corpus_split

def calculate_pair_frequency(word_frequency, corpus_split):
    pair_frequency = {}
    for word, freq in word_frequency.items():
        letterslist = corpus_split[word]
        for i in range(0, len(letterslist)-1):
            if len(letterslist) < 2:
                continue
            else:
                pair = letterslist[i] + letterslist[i + 1]
                if pair not in pair_frequency.keys():
                    pair_frequency[pair] = freq
                else:
                    pair_frequency[pair] += freq

    return pair_frequency

def get_max_pair(pair_frequency):
    max = 0
    max_pair = ""
    for pair in pair_frequency.keys():
        if pair_frequency[pair] > max:
            max_pair = pair
            max = pair_frequency[pair]
        else:
            continue

    return max_pair


def update_corpus_split(vocab, max_pair, word_frequency, corpus_split):
    vocab.append(max_pair)
    for word, freq in word_frequency.items():
        letterslist = corpus_split[word]
        for i in range(0, len(letterslist)-1):
            if len(letterslist) < 2:
                continue
            else:
                pair = letterslist[i] + letterslist[i + 1]
                if pair == max_pair:
                    letterslist[i] = max_pair
                    letterslist.pop(i+1)
        corpus_split[word] = letterslist


    return corpus_split

def looping_last_steps(loop_numbers):

    return 1



def main():

    parser = argparse.ArgumentParser(
        description="Tokenizes text file with byte pair encoding."
    )

    parser.add_argument("files", nargs="+", help="Input text files.")
    parser.add_argument(
        "--encoding",
        choices=["multi-hot", "count", "frequency", "tfidf"],
        default="count"
    )

    args = parser.parse_args()

    # Read and tokenize all documents
    documents = {
        filename: [
            tokenize(line)
            for line in read_text_file(filename).splitlines()
            if line.strip()
        ]
        for filename in args.files
    }

    # Create shared vocabulary and encoding
    all_documents = [
        document
        for file in documents.values()
        for document in file
    ]

    vocabulary = build_vocabulary(all_documents)
    encoded = encode_documents(all_documents, vocabulary, args.encoding)

    # Save separate .bow files
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    position = 0

    for filename, file_documents in documents.items():

        count = len(file_documents)

        output = {
            "encoding": args.encoding,
            "vocabulary": vocabulary,
            "documents": encoded[position:position + count]
        }

        with open(output_dir / (Path(filename).stem + ".bow"), "w") as file:
            json.dump(output, file, indent=2)

        position += count


if __name__ == "__main__":
    main()