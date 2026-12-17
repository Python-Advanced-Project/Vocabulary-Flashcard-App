import json


class SaveDetails:
    """Read, update, and write save.json without saving duplicates."""

    def __init__(self, save_file, details) -> None:
        self.save_file = save_file
        # details is already wrapped as {"date": ..., "details": ...}.
        self.details = details

    def _empty_save_data(self):
        # Return a new dictionary each time so callers never share one list.
        return {
            "words": [],
            "scores": [],
        }

    def _load_save_file(self):
        try:
            with open(self.save_file, "r", encoding="utf-8") as file:
                save_data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            # A missing file (first run) or broken JSON is treated as empty.
            return self._empty_save_data()

        # If the file contains a list/string/etc., reset it to the expected
        # dictionary shape instead of crashing later.
        if not isinstance(save_data, dict):
            return self._empty_save_data()

        # Ensure both sections are lists even if the file was edited by hand.
        if not isinstance(save_data.get("words"), list):
            save_data["words"] = []
        if not isinstance(save_data.get("scores"), list):
            save_data["scores"] = []

        return save_data

    def _write_save_file(self, save_data):
        # Overwrite the whole file with readable indentation.
        with open(self.save_file, "w", encoding="utf-8") as file:
            json.dump(save_data, file, indent=4)

    def _word_already_saved(self, save_data):
        # Check that self.details has the expected nested dictionary shape.
        if not isinstance(self.details, dict):
            return False

        details = self.details.get("details", {})
        if not isinstance(details, dict):
            return False

        # Normalise the word so "Run" and " run " count as the same word.
        word = str(details.get("word", "")).strip().lower()
        if not word:
            return False

        for entry in save_data.get("words", []):
            # Ignore malformed entries rather than failing the duplicate check.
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
        # Load fresh data before modifying so we do not overwrite changes made
        # since this object was created.
        save_data = self._load_save_file()

        # Make sure the section exists (useful for older or hand-edited files).
        if section not in save_data:
            save_data[section] = []

        # Check before appending so the same data is not saved twice.
        if section == "words" and self._word_already_saved(save_data):
            return False

        # For scores (and any other section), skip an exact duplicate entry.
        if self.details in save_data[section]:
            return False

        save_data[section].append(self.details)
        self._write_save_file(save_data)
        # Return True so callers can tell whether something was actually saved.
        return True

    def save_word(self):
        return self._append_to_section("words")

    def save_score(self):
        return self._append_to_section("scores")
