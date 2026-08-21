import json
import os


class UserModelStorage:

    def __init__(self, file_path="memory/user_model.json"):

        self.file_path = file_path

    def save(self, data):

        directory = os.path.dirname(self.file_path)

        if directory:
            os.makedirs(
                directory,
                exist_ok=True
            )

        with open(
            self.file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

    def load(self):

        if not os.path.exists(
            self.file_path
        ):

            return None

        try:

            with open(
                self.file_path,
                "r",
                encoding="utf-8"
            ) as file:

                return json.load(file)

        except (
            json.JSONDecodeError,
            OSError
        ):

            return None