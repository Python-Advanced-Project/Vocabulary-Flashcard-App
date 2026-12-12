"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class ParseJSON         -> Creates a FlashCard from the provided dictionary
"""


class ParseJSON:
    def __init__(self, source, headers=None) -> None:
        self.source = source
        self.headers = headers

        """
        TODO: Read the keys wanted (headers) from the JSON
        and return a dictionary containing that data.
        If the headers provided is None, don't parse anything and return the source
        and exit early with a notification that None was the header.
        """
