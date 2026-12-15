import json

"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class ParseJSON                 -> Returns a dictionary containing the wanted information in headers.
    TODO 2: class ParseToSaveFormat         -> Returns a dictionary containing the correct save dictionary format.
"""


class ParseJSON:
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
        self.source = source
        self.headers = headers

        """
        TODO: Read the keys wanted (headers) from the JSON
        and return a dictionary containing that data.
        """

    def _load_source(self):
        if isinstance(self.source, str):
            return json.loads(self.source)
        return self.source

    def _add_unique(self, items, value):
        if value not in items:
            items.append(value)

    def _extract_dictionary_fields(self, entry):
        extracted = {}

        # Only dictionary API entries have "word" or "meanings".
        if not isinstance(entry, dict):
            return extracted
        if "word" not in entry and "meanings" not in entry:
            return extracted

        if "word" in entry:
            extracted["word"] = entry["word"]

        # Use "phonetic" if present, otherwise the first "phonetics" text.
        phonetic = entry.get("phonetic")
        phonetics = entry.get("phonetics")
        if not phonetic and isinstance(phonetics, list):
            for item in phonetics:
                if isinstance(item, dict) and item.get("text"):
                    phonetic = item["text"]
                    break
        extracted["phonetic"] = phonetic

        # Group all meanings by part of speech.
        parts = {}
        meanings = entry.get("meanings")
        if isinstance(meanings, list):
            for meaning in meanings:
                if not isinstance(meaning, dict):
                    continue

                pos = meaning.get("partOfSpeech")
                if not pos:
                    continue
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

                        if part["definition"] is None and item.get("definition"):
                            part["definition"] = item["definition"]

                        synonyms = item.get("synonyms")
                        if isinstance(synonyms, list):
                            for synonym in synonyms:
                                self._add_unique(part["synonyms"], synonym)

                        antonyms = item.get("antonyms")
                        if isinstance(antonyms, list):
                            for antonym in antonyms:
                                self._add_unique(part["antonyms"], antonym)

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

        # Flatten each part of speech into sibling keys.
        for pos in ordered_positions:
            part = parts[pos]
            if part["definition"]:
                extracted[pos + "_definition"] = part["definition"]
            extracted[pos + "_synonyms"] = part["synonyms"]
            extracted[pos + "_antonyms"] = part["antonyms"]

        return extracted

    def parse(self):
        data = self._load_source()

        # Dictionary API returns a list with the entry first.
        if isinstance(data, list) and data and isinstance(data[0], dict):
            data = data[0]
        if not isinstance(data, dict):
            return {}

        extracted = self._extract_dictionary_fields(data)
        available = dict(data)
        available.update(extracted)

        result = {}
        if isinstance(self.headers, dict):
            # Dictionary headers include fallback values.
            for key in self.headers:
                if key in available:
                    result[key] = available[key]
                else:
                    result[key] = self.headers[key]
            # Add dynamic part-of-speech keys from the dictionary API.
            for key in extracted:
                if key not in result:
                    result[key] = extracted[key]
        else:
            # List headers only return keys that exist.
            for key in self.headers:
                if key in available:
                    result[key] = available[key]

        return result


class ParseToSaveFormat:
    def __init__(self, source, dateandtime) -> None:
        self.source = source
        self.dateandtime = dateandtime

        """TODO: Parse the source provided and return a
            dictionary that fits the save structure.
            {"date": ..., "details/score/total": ...}

            source: is the provided dictionary or JSON to parse.
            will likely be a denested dictionary.
            dateandtime: is the date and time dictionary for
            date and time provided.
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


"""
    DATETIME EXAMPLE FORMAT 

    dictionary = {
        "day": "Monday",
        "date": [dd, mm, yyyy],
        "time": [hh, mm]
    }
"""


"""
    EXAMPLE HEADER (DICTIONARY API OUTPUT AS SOURCE) 

    headers = {
        "word": "***", 
        "phonetic": "***",
    }

    The word, phonetic, and every part of speech's definition/synonyms/
    antonyms are flat siblings in the returned dictionary, ordered by
    part of speech (noun, verb, adverb, adjective, exclamation, ...):

    {
        "word": "run",
        "phonetic": "/ɹʊn/",
        "noun_definition": "noun definition example",
        "noun_synonyms": ["noun synonym example"],
        "noun_antonyms": ["noun antonym example"],
        "verb_definition": "verb definition example",
        "verb_synonyms": ["verb synonym example"],
        "verb_antonyms": ["verb antonym example"],
        "adverb_definition": "adverb definition example",
        "adverb_synonyms": ["adverb synonym example"],
        "adverb_antonyms": ["adverb antonym example"],
        "adjective_definition": "adjective definition example",
        "adjective_synonyms": ["adjective synonym example"],
        "adjective_antonyms": ["adjective antonym example"],
    }

    Definitions are included when available; synonyms and antonyms are
    always included for every part of speech the API returns.
    Include all of the keys in Gemini JSON output too.
"""

"""
    FREE DICTIONARY API FORMAT
[
    {
      "word": "hello",
      "phonetic": "həˈləʊ",
      "phonetics": [
        {
          "text": "həˈləʊ",
          "audio": "//ssl.gstatic.com/dictionary/static/sounds/20200429/hello--_gb_1.mp3"
        },
        {
          "text": "hɛˈləʊ"
        }
      ],
      "origin": "early 19th century: variant of earlier hollo ; related to holla.",
      "meanings": [
        {
          "partOfSpeech": "exclamation",
          "definitions": [
            {
              "definition": "used as a greeting or to begin a phone conversation.",
              "example": "hello there, Katie!",
              "synonyms": [],
              "antonyms": []
            }
          ]
        },
        {
          "partOfSpeech": "noun",
          "definitions": [
            {
              "definition": "an utterance of ‘hello’; a greeting.",
              "example": "she was getting polite nods and hellos from people",
              "synonyms": [],
              "antonyms": []
            }
          ]
        },
        {
          "partOfSpeech": "verb",
          "definitions": [
            {
              "definition": "say or shout ‘hello’.",
              "example": "I pressed the phone button and helloed",
              "synonyms": [],
              "antonyms": []
            }
          ]
        }
      ]
    }
]

"""

"""
GEMINI OUTPUT FORMAT
JSON_SCHEMA = {
    "explanation": "Simple explanation of the provided word",
    "examples": {
        "sentence_1": "Example sentence of the provided word",
        "sentence_2": "Example sentence of the provided word",
    },
    "questions": {
        "question_1": "Quiz question based in vocabulary building on the provided word",
        "question_2": "Quiz question based in vocabulary building on the provided word",
        "question_3": "Quiz question based in vocabulary building on the provided word",
    },
    "tricks": "Memory tricks based in vocabulary building for the provided word",
}

"""
