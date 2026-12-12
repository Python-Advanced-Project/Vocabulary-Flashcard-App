"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class DictionaryAPI         -> Creates and returns a URL using the API url and word provided
"""

import requests


class DictionaryAPI:
    def __init__(self, url) -> None:
        self.url = url

        """
        TODO: Add a function that calls the Free Dictionary
        API using the provided url and returns a response
        """
