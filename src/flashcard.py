"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class FlashCard         -> Creates a FlashCard from the provided dictionary
"""


class FlashCard:
    def __init__(self, word, dictionary_output, gemini_output, datetime_output) -> None:
        self.word = word
        self.dictionary_output = dictionary_output
        self.gemini_output = gemini_output
        self.datetime_output = datetime_output

        """
        TODO: Create and return a single clean dictionary from 
        the provided word and dictionary values, arranged one after the other
        just like their variables are.
        """


"""
    EXAMPLE INPUT (DICTIONARY OUTPUT) 

    headers = {
        "word": "***", 
        "phonetic": "***",
        "noun": "noun example",
        "verb": "verb example",
        "noun_synonyms": "noun synonym exmple",
        "verb_synonyms": "verb synonym exmple",
    }

    Basically combine the dictionary outputs and use the dictionary
    version if two keys from both dictionaries are the same. Except for
    word which is specifically passed in I don't expect them to be. 
    Just being cautious.
"""


"""
    DATETIME EXAMPLE FORMAT 

    dictionary = {
        "day": "Monday",
        "date": [dd, mm, yyyy],
        "time": [hh, mm]
    }
"""
