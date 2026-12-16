"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: FlashCard.to_dict       -> Joins the word, dictionary, Gemini, and datetime outputs into one dictionary.
"""


class FlashCard:
    """
    What this class is for
    ----------------------
    A FlashCard holds everything we know about one word:
    - the word itself,
    - the dictionary API output,
    - the Gemini output,
    - the date and time it was saved.

    The rest of the app needs one flat dictionary per flashcard so it can be
    saved as JSON. Your job is to add a method that joins the four pieces.

    Keep it simple:
    - No new imports.
    - No new classes.
    - Do not change the __init__ parameters.
    """

    def __init__(self, word, dictionary_output, gemini_output, datetime_output) -> None:
        self.word = word
        self.dictionary_output = dictionary_output
        self.gemini_output = gemini_output
        self.datetime_output = datetime_output

    def to_dict(self):
        """
        TODO 1: Return one combined dictionary for this flashcard.

        The four inputs are already stored on self. Join them like this:

        1. Start with the word so it appears first:
               combined = {"word": self.word}

        2. Add the Gemini output:
               combined.update(self.gemini_output)

        3. Add the dictionary output:
               combined.update(self.dictionary_output)

        4. Set the word again:
               combined["word"] = self.word

        5. Add the date and time output:
               combined.update(self.datetime_output)

        6. Return combined.

        Why Gemini first and the dictionary second?
        If both dictionaries have the same key, the second one wins.
        We want the dictionary API values to win, so the dictionary output
        must be added after the Gemini output.

        Why set "word" separately?
        The word was passed to __init__ on purpose. Use that exact value for
        the "word" key so the flashcard always shows the word the user searched.
        Setting it again after the dictionary update makes sure a "word" key
        inside dictionary_output cannot replace it.

        Use only these dictionary methods:
            combined = {"word": self.word}
            combined.update(...)
            combined["word"] = ...
        Do not use loops, list comprehensions, or extra imports.

        Example:
            flashcard = FlashCard("run", dictionary_output, gemini_output, datetime_output)
            saved_details = flashcard.to_dict()
        """
        pass


"""
    EXAMPLE INPUT (DICTIONARY OUTPUT)

    The dictionary output comes from ParseJSON in utils/parser.py.
    It is already a flat dictionary, for example:

    dictionary_output = {
        "word": "run",
        "phonetic": "/rʌn/",
        "noun_definition": "an act of running",
        "noun_synonyms": ["jog", "sprint"],
        "noun_antonyms": [],
        "verb_definition": "move quickly on foot",
        "verb_synonyms": ["jog", "dash"],
        "verb_antonyms": ["walk"],
    }

    The Gemini output is also a dictionary, for example:

    gemini_output = {
        "explanation": "To run means to move quickly on your feet.",
        "examples": ["She runs every morning.", "He ran to the bus."],
        "questions": [...],
        "tricks": "Think of running shoes.",
    }

    If both dictionaries have the same key, the dictionary output wins.
    The "word" key should always use the word passed to __init__.
"""


"""
    DATETIME EXAMPLE FORMAT

    datetime_output = {
        "day": "Monday",
        "date": [dd, mm, yyyy],
        "time": [hh, mm]
    }
"""
