"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class SaveDetails         -> Creates a new JSON file and appends save details in correct place
"""


class SaveDetails:
    def __init__(self, save_file, details) -> None:
        self.save_file = save_file
        self.details = details

        """
            TODO: Save by appending to the exact section of the save JSON
            required for each save detail using three functions:
            def save_word()
            def save_flashcard()
            def save_score()

            save_file: is the absolute path to the JSON save file.
            details: is a dictionary formatted into the correct format for
            the save JSON structure.
        """


"""
    EXAMPLE SAVE STRUCTURE

    {
        "words": [
            {"date": [dd, mm, yyyy], "details": {word details, likely dictionaries parsed from JSON}},
            {"date": [dd, mm, yyyy], "details": {word details, likely dictionaries parsed from JSON}}
        ],
        "flashcards": [
            {"date": [dd, mm, yyyy], "details": {flashcard dictionary},
            {"date": [dd, mm, yyyy], "details": {flashcard dictionary}
        ]
        "scores": [
            {"date": [dd, mm, yyyy], "score": <score gotten>, "total":, <total score for the quiz>},
            {"date": [dd, mm, yyyy], "score": <score gotten>, "total":, <total score for the quiz>}
        ]
    }
"""
