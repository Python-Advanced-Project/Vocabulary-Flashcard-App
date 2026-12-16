import json


class SaveDetails:
    def __init__(self, save_file, details) -> None:
        self.save_file = save_file
        self.details = details

    def _load_save_file(self):
        try:
            with open(self.save_file, "r", encoding="utf-8") as file:
                save_data = json.load(file)
            return save_data
        except FileNotFoundError:
            return {
                "words": [],
                "flashcards": [],
                "scores": []
            }
        except json.JSONDecodeError:
            return {
                "words": [],
                "flashcards": [],
                "scores": []
            }

    def _write_save_file(self, save_data):
        with open(self.save_file, "w", encoding="utf-8") as file:
            json.dump(save_data, file, indent=4)

    def _append_to_section(self, section):
        save_data = self._load_save_file()

        if section not in save_data:
            save_data[section] = []

        save_data[section].append(self.details)
        self._write_save_file(save_data)

    def save_word(self):
        self._append_to_section("words")

    def save_flashcard(self):
        self._append_to_section("flashcards")

    def save_score(self):
        self._append_to_section("scores")