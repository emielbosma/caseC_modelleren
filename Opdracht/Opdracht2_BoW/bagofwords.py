"""
Script for converting text files into Bag of words representation
"""

__author__ = "Emiel Bosma"

import argparse
import json
from pathlib import Path

from nlp import read_text_file, tokenize, build_vocabulary, encode_documents


def main():

    parser = argparse.ArgumentParser(
        description="Convert text files into Bag-of-Words representations."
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