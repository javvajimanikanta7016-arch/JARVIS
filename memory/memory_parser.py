class MemoryParser:

    def parse(self, text):

        text = text.lower().strip()

        # --------------------
        # REMEMBER
        # --------------------

        if text.startswith("remember that "):

            sentence = text.replace("remember that ", "", 1)

            if " is " in sentence:

                key, value = sentence.split(" is ", 1)

                key = key.strip().replace(" ", "_")

                if key.startswith("my_"):
                    key = key[3:]

                value = value.strip()

                return {
                    "action": "remember",
                    "key": key,
                    "value": value
                }

        # --------------------
        # RECALL
        # --------------------

        if text.startswith("what is my "):

            key = text.replace("what is my ", "", 1)

            key = key.replace("?", "").strip().replace(" ", "_")

            return {
                "action": "recall",
                "key": key
            }

        return None