import json


class SaveDetails:
    def __init__(self, save_file, details) -> None:
        self.save_file = save_file
        self.details = details

    def _empty_save_data(self):
        return {
            "words": [],
            "scores": [],
        }

    def _load_save_file(self):
        try:
            with open(self.save_file, "r", encoding="utf-8") as file:
                save_data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return self._empty_save_data()

        if not isinstance(save_data, dict):
            return self._empty_save_data()

        # Flashcards are rebuilt from saved words, so never keep a flashcards list.
        save_data.pop("flashcards", None)
        if not isinstance(save_data.get("words"), list):
            save_data["words"] = []
        if not isinstance(save_data.get("scores"), list):
            save_data["scores"] = []

        return save_data

    def _write_save_file(self, save_data):
        save_data.pop("flashcards", None)
        with open(self.save_file, "w", encoding="utf-8") as file:
            json.dump(save_data, file, indent=4)

    def _word_already_saved(self, save_data):
        if not isinstance(self.details, dict):
            return False

        details = self.details.get("details", {})
        if not isinstance(details, dict):
            return False

        word = str(details.get("word", "")).strip().lower()
        if not word:
            return False

        for entry in save_data.get("words", []):
            if not isinstance(entry, dict):
                continue
            saved_details = entry.get("details", {})
            if not isinstance(saved_details, dict):
                continue
            saved_word = str(saved_details.get("word", "")).strip().lower()
            if saved_word == word:
                return True

        return False

    def _append_to_section(self, section):
        save_data = self._load_save_file()

        if section not in save_data:
            save_data[section] = []

        # Check before appending so the same data is not saved twice.
        if section == "words" and self._word_already_saved(save_data):
            return False

        if self.details in save_data[section]:
            return False

        save_data[section].append(self.details)
        self._write_save_file(save_data)
        return True

    def save_word(self):
        return self._append_to_section("words")

    def save_score(self):
        return self._append_to_section("scores")
