#!/usr/bin/env python3

"""
N-gram tekstgeneratie
"""

__author__ = "Maartje van der Hulst"

## CODE

# Imports
import sys
sys.path.append("..")
import argparse
import nlp
import json
from pathlib import Path

# Constants


# Functions
def ngram_counts(lower_case_corpus, N):
    """
    
    """
    n_1_gram_counts = {}
    n_gram_counts = {}
    n = N - 1
    # Sliding through corpus to get n-1-gram and ngram counts
    for i in range(len(lower_case_corpus) - n):
        # Getting n-1-gram and ngram at each slide
        n_nums = [a for a in range(n)]
        n_1_nums = [a for a in range(n-1)]
        n_1_gram = [lower_case_corpus[i+b] for b in n_1_nums]
        n_1_gram = tuple(n_1_gram)
        n_gram = [lower_case_corpus[i+c] for c in n_nums]
        n_gram = tuple(n_gram)

        # Keeping track of the n-1 gram counts
        if n_1_gram in n_1_gram_counts.keys():
            n_1_gram_counts[n_1_gram] += 1
        else:
            n_1_gram_counts[n_1_gram] = 1
        
        # Keeping track of n-gram counts
        if n_gram in n_gram_counts.keys():
            n_gram_counts[n_gram] += 1
        else:
            n_gram_counts[n_gram] = 1


    return n_1_gram_counts, n_gram_counts

  
def suggest_next_word(token, n_1_gram_counts, n_gram_counts, vocab):
    """
    Suggests the next word given a token
    """

    # Calculating probability for each word in vocab
    vocab_probabilities = {}
    for vocab_word in vocab:
        test_ngram = (token[0], token[1], vocab_word)
        test_n_1gram = (token[0], token[1])

        test_ngram_count = n_gram_counts.get(test_ngram, 0)
        test_n_1gram_count = n_1_gram_counts.get(test_n_1gram, 0)
        
        probability = test_ngram_count / test_n_1gram_count
        vocab_probabilities[vocab_word] = probability
    
    # Sorting the vocab probability in descending order to get top probable words
    top_suggestion = sorted(vocab_probabilities.items(), key=lambda x: x[1], reverse=True)[0]
    return top_suggestion

def get_all_predictions(lower_case_corpus, start, N, length, n_1_gram_counts, n_gram_counts, vocab):
    """
    gets all predicted words using the start, n & length form user.
    """
    start_token = lower_case_corpus[start:start+N]
    predicted = []
    for i in range(length):
        next_word = suggest_next_word(start_token, n_1_gram_counts, n_gram_counts, vocab)
        predicted.append(next_word)
        start_token = start_token[1:] + next_word

    return predicted

# Main
def main():
    """
    needs .tok token data file
    """
    # file = args[1]
    # tokens = nlp.read_text_file(file)
    parser = argparse.ArgumentParser(
        description="Predicts the next n number of tokens given a .tok file and write the predicted ones to a new .tok file"
    )

    parser.add_argument("file", help="Input token file.")
    parser.add_argument(
        "start",
        type=int,
        default="5",
        help="The tokenindex which the text prediction should start at."
    )
    parser.add_argument(
            "ngram",
            type=int,
            help="The n-gram to use in the prediction modeltraining.",
            default="3"
        )
    parser.add_argument(
            "length",
            type=int,
            help="The number of tokens to predict after the starting token.",
            default="5"
        )

    args = parser.parse_args()

    # Read tokenized file
    document = nlp.read_text_file(args.file)
    
    # create vocubulary
    vocabulary = nlp.build_vocabulary(document)
    n_1_gram_counts, n_gram_counts = ngram_counts(document, args.ngrams)
    prediction_list = get_all_predictions(document, args.start, args.ngram, args.length, 
                        n_1_gram_counts, n_gram_counts, vocab=vocabulary)


    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    output = {
        "start position": args.start,
        "n gram": args.ngram,
        "length prediction": args.length,
        "predicted text" : prediction_list
    }

    with open(output_dir / (Path(args.file).stem + "_predected.tok"), "w") as file:
        json.dump(output, file, indent=2)




    return 0

if __name__ == "__main__":
    exitcode = main(sys.argv)
    sys.exit(exitcode)