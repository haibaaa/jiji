import spacy

nlp = spacy.load(name="en_core_web_lg")


def main():
    doc1 = nlp("i like bananas")
    doc2 = nlp("you love bananas")
    print(doc2.similarity(doc1))


if __name__ == "__main__":
    main()
