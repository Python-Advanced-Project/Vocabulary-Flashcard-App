"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class SaveDetails         -> Creates a new JSON file and appends save details in the correct place.
        - _load_save_file()           -> Reads the JSON file, or returns an empty save structure.
        - _write_save_file()          -> Writes the save dictionary back to the JSON file.
        - _append_to_section()        -> Adds self.details to one section.
        - save_word()                 -> Saves to "words".
        - save_flashcard()            -> Saves to "flashcards".
        - save_score()                -> Saves to "scores".
"""

import json


class SaveDetails:
    """
    What this class is for
    ----------------------
    This class is the only place that writes to the save JSON file.
    It takes one dictionary (self.details) and adds it to the correct list:

        save_word()      -> "words"
        save_flashcard() -> "flashcards"
        save_score()     -> "scores"

    The caller is responsible for building self.details in the right shape.
    For example:

        word:       {"date": [dd, mm, yyyy], "details": {...}}
        flashcard:  {"date": [dd, mm, yyyy], "details": {...}}
        score:      {"date": [dd, mm, yyyy], "score": 3, "total": 5}

    Keep it simple:
    - Only use the json module.
    - Do not use pandas, os, or pathlib.
    - Do not change the __init__ parameters.
    - Do not rebuild self.details here. Just append it.
    """

    def __init__(self, save_file, details) -> None:
        self.save_file = save_file
        self.details = details

    def _load_save_file(self):
        """
        TODO: Read the save file and return its dictionary.

        Steps:
        1. Try to open self.save_file in read mode with encoding="utf-8".
        2. Use json.load(file) to turn the file contents into a dictionary.
        3. Return that dictionary.
        4. If the file does not exist yet, catch FileNotFoundError and return
           a fresh empty save structure.
        5. If the file exists but is empty or broken JSON, catch
           json.JSONDecodeError and return the same fresh structure.

        A fresh structure is:

            {
                "words": [],
                "flashcards": [],
                "scores": []
            }

        Write the dictionary out by hand in the except block. Do not reuse a
        shared constant, because the lists inside it would be changed by later
        saves.

        Beginner tip:
            with open(...) as file:
                ...
        closes the file automatically. Do not call file.close() yourself.
        """
        pass

    def _write_save_file(self, save_data):
        """
        TODO: Write the whole save dictionary back to the JSON file.

        Steps:
        1. Open self.save_file in write mode ("w") with encoding="utf-8".
        2. Use json.dump(save_data, file, indent=4) so the file is readable.
        3. Let the with block close the file.

        Opening with "w" creates the file if it is missing, which is exactly
        what we want the first time someone saves something.
        """
        pass

    def _append_to_section(self, section):
        """
        TODO: Add self.details to one section of the save file.

        This helper is shared by the three public methods below so the file
        reading and writing logic only lives in one place.

        Steps:
        1. save_data = self._load_save_file()
        2. If section is not in save_data, set save_data[section] = [].
           This keeps old save files working if a section is missing.
        3. save_data[section].append(self.details)
        4. self._write_save_file(save_data)

        section will be one of: "words", "flashcards", "scores".
        """
        pass

    def save_word(self):
        """
        TODO: Save a word.

        Call self._append_to_section("words").
        That is the whole method.
        """
        pass

    def save_flashcard(self):
        """
        TODO: Save a flashcard.

        Call self._append_to_section("flashcards").
        """
        pass

    def save_score(self):
        """
        TODO: Save a quiz score.

        Call self._append_to_section("scores").
        """
        pass


"""
    EXAMPLE SAVE STRUCTURE

    {
        "words": [
            {"date": [dd, mm, yyyy], "details": {word details, likely dictionaries parsed from JSON}},
            {"date": [dd, mm, yyyy], "details": {word details, likely dictionaries parsed from JSON}}
        ],
        "flashcards": [
            {"date": [dd, mm, yyyy], "details": {flashcard dictionary}},
            {"date": [dd, mm, yyyy], "details": {flashcard dictionary}}
        ],
        "scores": [
            {"date": [dd, mm, yyyy], "score": <score gotten>, "total": <total score for the quiz>},
            {"date": [dd, mm, yyyy], "score": <score gotten>, "total": <total score for the quiz>}
        ]
    }

    ParseToSaveFormat in utils/parser.py builds the {"date": ..., "details": ...}
    wrapper. SaveDetails only chooses the correct list and appends it.
"""
