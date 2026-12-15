import requests

"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class DictionaryAPI         -> Returns a JSON response from the request called on the dictionary API url.
"""


class DictionaryAPI:
    def __init__(self, url) -> None:
        self.url = url

        """
        TODO: Add a function that calls the Free Dictionary
        API using the provided url and returns a JSON response
        """

    def get_response(self):
        try:
            response = requests.get(self.url)
        except requests.exceptions.HTTPError as error:
            return error
        else:
            return response.json()
