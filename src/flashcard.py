class FlashCard:
    def __init__(self, word, dictionary_output, gemini_output, datetime_output) -> None:
        self.word = word
        self.dictionary_output = dictionary_output
        self.gemini_output = gemini_output
        self.datetime_output = datetime_output

    def to_dict(self):
        # Step 1 - Start with the word so it appears first
        combined = {"word": self.word}

        # Step 2 - Add the Gemini output
        combined.update(self.gemini_output)

        # Step 3 - Add the dictionary output (wins over Gemini on shared keys)
        combined.update(self.dictionary_output)

        # Step 4 - Set the word again so it can't be replaced
        combined["word"] = self.word

        # Step 5 - Add the date and time output
        combined.update(self.datetime_output)

        # Step 6 - Return the combined dictionary
        return combined
