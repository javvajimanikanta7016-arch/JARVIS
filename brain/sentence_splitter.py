class SentenceSplitter:

    CONNECTORS = {
        "and",
        "then",
        "next",
        "after"
    }

    def split(self, text):

        text = text.lower().strip()

        parts = []

        current = []

        words = text.split()

        skip_next = False

        for i, word in enumerate(words):

            if skip_next:
                skip_next = False
                continue

            if word in self.CONNECTORS:

                if current:
                    parts.append(" ".join(current))
                    current = []

                # Handle "after that"
                if (
                    word == "after"
                    and i + 1 < len(words)
                    and words[i + 1] == "that"
                ):
                    skip_next = True

            else:

                current.append(word)

        if current:
            parts.append(" ".join(current))

        return parts