from brain.sentence_splitter import SentenceSplitter

splitter = SentenceSplitter()

result = splitter.split(
    "open chrome and search python and save note"
)

print(result)