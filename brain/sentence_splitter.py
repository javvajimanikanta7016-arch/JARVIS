class SentenceSplitter:

    def split(self, text):

        text = text.lower().strip()

        parts = []

        current = ""

        words = text.split()

        for word in words:

            if word == "and":

                if current.strip():

                    parts.append(current.strip())

                current = ""

            else:

                current += word + " "

        if current.strip():

            parts.append(current.strip())

        return parts