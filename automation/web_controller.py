import webbrowser


class WebController:

    def __init__(self):
        self.websites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "github": "https://github.com",
            "chat gpt": "https://chatgpt.com"
        }

    def open_website(self, website):

        if website in self.websites:
            webbrowser.open(self.websites[website])
            return True

        return False