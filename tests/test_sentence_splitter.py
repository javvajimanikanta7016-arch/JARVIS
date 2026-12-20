"""Manual diagnostic; not run during automated test collection."""

if __name__ == "__main__":
    from brain.sentence_splitter import SentenceSplitter

    splitter = SentenceSplitter()

    print(splitter.split(
        "open chrome then search python after that save note"
    ))
