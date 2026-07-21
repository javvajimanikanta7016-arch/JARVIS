import webbrowser
import urllib.parse


class SearchController:

    def search_google(self, query):

        query = urllib.parse.quote(query)

        url = f"https://www.google.com/search?q={query}"

        webbrowser.open(url)

        return True