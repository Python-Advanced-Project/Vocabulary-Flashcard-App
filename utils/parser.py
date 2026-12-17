import json


class ParseJSON:
    """Flatten API responses into simple dictionaries using requested headers.

    It handles two input sources:
    - the Dictionary API response (a list/dictionary with "word" and "meanings")
    - the Gemini response (a JSON string with explanation/examples/questions/tricks)
    """

    # Preferred display order for parts of speech. Known ones come first so
    # the GUI shows them in a predictable order; any unknown part of speech is
    # appended alphabetically afterwards.
    _POS_ORDER = [
        "noun",
        "verb",
        "adverb",
        "adjective",
        "exclamation",
        "interjection",
        "pronoun",
        "preposition",
        "conjunction",
        "determiner",
        "article",
        "numeral",
        "particle",
    ]

    def __init__(self, source, headers) -> None:
        # source may already be a dictionary/list (DictionaryAPI) or a JSON
        # string (GeminiAPI). headers may be a dictionary with fallback values
        # or a list of keys to keep.
        self.source = source
        self.headers = headers

    def _load_source(self):
        # Gemini returns a JSON string, so decode it first.
        if isinstance(self.source, str):
            try:
                return json.loads(self.source)
            except json.JSONDecodeError as error:
                # Give the caller context instead of a bare JSON error.
                raise ValueError("Could not read API response as json: " + str(error))
        # DictionaryAPI already decoded its response into Python objects.
        return self.source

    def _add_unique(self, items, value):
        # Keep the first occurrence only, preserving the API's order.
        if value not in items:
            items.append(value)

    def _extract_dictionary_fields(self, entry):
        """Turn a Dictionary API entry into flat <pos>_definition/synonyms/antonyms keys."""
        extracted = {}

        # Only dictionary API entries have "word" or "meanings". This check
        # also lets ParseJSON ignore Gemini dictionaries, which have neither.
        if not isinstance(entry, dict):
            return extracted
        if "word" not in entry and "meanings" not in entry:
            return extracted

        if "word" in entry:
            extracted["word"] = entry["word"]

        # Use "phonetic" if present; otherwise fall back to the first
        # "phonetics" item that has text, because the API sometimes omits the
        # top-level "phonetic" field.
        phonetic = entry.get("phonetic")
        phonetics = entry.get("phonetics")
        if not phonetic and isinstance(phonetics, list):
            for item in phonetics:
                if isinstance(item, dict) and item.get("text"):
                    phonetic = item["text"]
                    break
        extracted["phonetic"] = phonetic

        # Group all meanings by part of speech. The API can return several
        # meanings with the same part of speech, so they are merged here.
        parts = {}
        meanings = entry.get("meanings")
        if isinstance(meanings, list):
            for meaning in meanings:
                # Skip malformed items instead of failing the whole response.
                if not isinstance(meaning, dict):
                    continue

                pos = meaning.get("partOfSpeech")
                if not pos:
                    continue
                # Normalise the part of speech so "Noun" and " noun " match
                # the same bucket and the output keys stay consistent.
                pos = str(pos).strip().lower()
                if not pos:
                    continue

                if pos not in parts:
                    parts[pos] = {
                        "definition": None,
                        "synonyms": [],
                        "antonyms": [],
                    }
                part = parts[pos]

                definitions = meaning.get("definitions")
                if isinstance(definitions, list):
                    for item in definitions:
                        if not isinstance(item, dict):
                            continue

                        # The flat format has only one definition key per part
                        # of speech, so keep the first definition found.
                        if part["definition"] is None and item.get("definition"):
                            part["definition"] = item["definition"]

                        # Synonyms/antonyms can live on each definition item.
                        synonyms = item.get("synonyms")
                        if isinstance(synonyms, list):
                            for synonym in synonyms:
                                self._add_unique(part["synonyms"], synonym)

                        antonyms = item.get("antonyms")
                        if isinstance(antonyms, list):
                            for antonym in antonyms:
                                self._add_unique(part["antonyms"], antonym)

                # They can also live directly on the meaning object.
                synonyms = meaning.get("synonyms")
                if isinstance(synonyms, list):
                    for synonym in synonyms:
                        self._add_unique(part["synonyms"], synonym)

                antonyms = meaning.get("antonyms")
                if isinstance(antonyms, list):
                    for antonym in antonyms:
                        self._add_unique(part["antonyms"], antonym)

        # Known parts of speech first, in _POS_ORDER.
        ordered_positions = []
        for pos in self._POS_ORDER:
            if pos in parts:
                ordered_positions.append(pos)

        # Any other part of speech goes after them, alphabetically.
        extra_positions = []
        for pos in parts:
            if pos not in ordered_positions:
                extra_positions.append(pos)
        extra_positions.sort()
        ordered_positions.extend(extra_positions)

        # Flatten each part of speech into sibling keys such as
        # "noun_definition", "noun_synonyms", and "noun_antonyms".
        for pos in ordered_positions:
            part = parts[pos]
            # Definitions are optional, but synonyms/antonyms are always added
            # as lists so the GUI can rely on the key existing.
            if part["definition"]:
                extracted[pos + "_definition"] = part["definition"]
            extracted[pos + "_synonyms"] = part["synonyms"]
            extracted[pos + "_antonyms"] = part["antonyms"]

        return extracted

    def parse(self):
        """Return a dictionary containing only the requested headers/fields."""
        data = self._load_source()

        # The Dictionary API returns a list with the entry first. Unwrap it so
        # the rest of the method can work with one dictionary.
        if isinstance(data, list) and data and isinstance(data[0], dict):
            data = data[0]
        if not isinstance(data, dict):
            return {}

        # Extract flattened dictionary fields (empty for Gemini responses).
        extracted = self._extract_dictionary_fields(data)
        # Build a combined view so headers can also pick up flattened keys.
        available = dict(data)
        available.update(extracted)

        result = {}
        if isinstance(self.headers, dict):
            # Dictionary headers include fallback values: if the API did not
            # provide a key, use the default from headers.
            for key in self.headers:
                if key in available:
                    result[key] = available[key]
                else:
                    result[key] = self.headers[key]
            # Add dynamic part-of-speech keys from the dictionary API. These
            # are not listed in headers because they depend on the word.
            for key in extracted:
                if key not in result:
                    result[key] = extracted[key]
        else:
            # List headers only return keys that exist in the source.
            for key in self.headers:
                if key in available:
                    result[key] = available[key]

        return result


class ParseToSaveFormat:
    """Wrap word/score details in the date+details shape used by save.json."""

    def __init__(self, source, dateandtime) -> None:
        self.source = source
        self.dateandtime = dateandtime

    def get_save(self) -> dict:
        # Both saved words and saved scores use the same entry wrapper:
        # {"date": [dd, mm, yyyy], "details": <the thing being saved>}.
        combined = {"date": self.dateandtime["date"], "details": self.source}

        return combined
