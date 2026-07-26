from brain.sentence_splitter import SentenceSplitter

splitter = SentenceSplitter()

print(splitter.split(
    "open chrome then search python after that save note"
))