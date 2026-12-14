#!/usr/bin/env python3

"""
Byte pair tokenisatie
"""

__author__ = "Maartje van der Hulst"

import sys
sys.path.append("..")
import argparse
import json
from pathlib import Path
from nlp import read_text_file, tokenize

corpus_split = {}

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
    # print(vocab)
    return vocab

def make_corpus_split(word_frequency):
    global corpus_split
    corpus_split = {word: [letter for letter in word] for word in word_frequency.keys()}
    # print(corpus_split)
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
    # print(pair_frequency)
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
    # print(max)
    # print(max_pair)
    return max_pair, max


def update_corpus_split(vocab, max_pair, word_frequency, corpus_split):

    vocab.append(max_pair)
    
    for word, freq in word_frequency.items():
        letterslist = corpus_split[word]
        one_short = False
        for i in range(0, len(letterslist)-1):
            
            if len(letterslist) < 2:
                continue
            else:
                if one_short is True:
                    pair = letterslist[i-1] + letterslist[i]
                elif one_short is False:
                    pair = letterslist[i] + letterslist[i + 1]
                print(pair)
                if pair == max_pair:
                    one_short = True
                    letterslist[i] = max_pair
                    letterslist.pop(i+1)
                    print(letterslist)
                    corpus_split[word] = letterslist
                    


    # print(corpus_split)
    return corpus_split

def looping_last_steps(word_frequency, corpus_split, vocab, tokensnumber=None, tokensfrequency=None):

    for i in range(len(corpus_split)):
        if tokensfrequency == None:
            if tokensnumber >= len(vocab):
                pair_frequency = calculate_pair_frequency(word_frequency, corpus_split)
                max_pair, max = get_max_pair(pair_frequency)
                update_corpus_split(vocab, max_pair, word_frequency, corpus_split)
            else:
                return corpus_split
        if tokensnumber == None:
            pair_frequency = calculate_pair_frequency(word_frequency, corpus_split)
            max_pair, max = get_max_pair(pair_frequency)
            if tokensfrequency > max:
                return corpus_split
            else:
                update_corpus_split(vocab, max_pair, word_frequency, corpus_split)

    # print(corpus_split)
    return corpus_split

def encode_tokens(vocabulary, corpus_split, corpus):
    translate_dict = {}
    encoded_tokens = []
    for n, letter in enumerate(vocabulary):
        translate_dict[letter] = n

    for word in corpus:
        tokens = corpus_split[word]
        for token in tokens:
            number = translate_dict[token]
            encoded_tokens.append(number)

    return encoded_tokens

def main():

    parser = argparse.ArgumentParser(
        description="Tokenizes text file with byte pair encoding."
    )

    parser.add_argument("--file", help="Input text files.")
    parser.add_argument(
        "--tokensnumber",
        required=False,
        type=int,
        default=20
    )
    parser.add_argument(
        "--tokensfrequency",
        type=int,
        required=False
    )

    args = parser.parse_args()

    # Read and text file
    document = read_text_file(args.file)
    corpus = tokenize(document)

    global split_corpus

    word_frequency = get_word_frequencies(corpus)
    vocabulary = get_vocabulary(corpus)
    split_corpus = make_corpus_split(word_frequency)

    

    def_corpus_split = looping_last_steps(word_frequency, split_corpus, 
                                          vocabulary, tokensnumber=args.tokensnumber,
                                          tokensfrequency=args.tokensfrequency)


    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    output_enc = {        
        "minimal frequency to create new token needed": args.tokensfrequency,
        "amount of tokens": len(vocabulary),
        "tokens per word": def_corpus_split,
        "vocabulary": vocabulary,
    }

    with open(output_dir / (Path(args.file).stem + ".enc"), "w") as file:
        json.dump(output_enc, file, indent=2)


    encoded_text = encode_tokens(vocabulary, split_corpus, corpus)
    with open(output_dir / (Path(args.file).stem + ".tok"), "w") as file:
            json.dump(encoded_text, file, indent=2)
    


if __name__ == "__main__":
    main()