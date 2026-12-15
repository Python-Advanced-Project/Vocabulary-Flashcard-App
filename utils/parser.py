import json

"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class ParseJSON                 -> Returns a dictionary containing the wanted information in headers.
    TODO 2: class ParseToSaveFormat         -> Returns a dictionary containing the correct save dictionary format.
"""


class ParseJSON:
    def __init__(self, source, headers=None) -> None:
        self.source = source
        self.headers = headers

        """
        TODO: Read the keys wanted (headers) from the JSON
        and return a dictionary containing that data.
        If the headers provided is None, don't parse anything and return the source
        denested.
        """

    def _load_source(self):
        if isinstance(self.source, str):
            return json.loads(self.source)
        return self.source

    def _denest(self, data, prefix="", result=None):
        if result is None:
            result = {}

        if isinstance(data, dict):
            for key, value in data.items():
                new_key = f"{prefix}_{key}" if prefix else str(key)
                self._denest(value, new_key, result)
        elif isinstance(data, list):
            for index, item in enumerate(data):
                new_key = f"{prefix}_{index}" if prefix else str(index)
                self._denest(item, new_key, result)
        else:
            key_name = prefix if prefix else "value"
            result[key_name] = data

        return result

    def _extract_dictionary_fields(self, entry):
        extracted = {}
        if not isinstance(entry, dict):
            return extracted

        if "word" in entry:
            extracted["word"] = entry.get("word")

        phonetic = entry.get("phonetic")
        if not phonetic and isinstance(entry.get("phonetics"), list):
            for p in entry["phonetics"]:
                if isinstance(p, dict) and p.get("text"):
                    phonetic = p["text"]
                    break
        extracted["phonetic"] = phonetic

        meanings = entry.get("meanings", [])
        if isinstance(meanings, list):
            for meaning in meanings:
                if not isinstance(meaning, dict):
                    continue
                pos = meaning.get("partOfSpeech")
                definitions = meaning.get("definitions", [])
                first_def = None
                synonyms = []
                if isinstance(definitions, list):
                    for d in definitions:
                        if isinstance(d, dict):
                            if first_def is None and d.get("definition"):
                                first_def = d.get("definition")
                            if isinstance(d.get("synonyms"), list):
                                synonyms.extend(d["synonyms"])
                if isinstance(meaning.get("synonyms"), list):
                    synonyms.extend(meaning["synonyms"])

                if pos == "noun":
                    extracted["noun"] = first_def
                    extracted["noun_synonyms"] = synonyms
                elif pos == "verb":
                    extracted["verb"] = first_def
                    extracted["verb_synonyms"] = synonyms

        return extracted

    def parse(self):
        data = self._load_source()
        denested = self._denest(data)

        if self.headers is None:
            return denested

        combined = dict(denested)
        if isinstance(data, list) and data and isinstance(data[0], dict):
            combined.update(self._extract_dictionary_fields(data[0]))
        elif isinstance(data, dict):
            combined.update(self._extract_dictionary_fields(data))

        if isinstance(self.headers, dict):
            result = {}
            for key in self.headers:
                if key in combined:
                    result[key] = combined[key]
                else:
                    result[key] = self.headers[key]
            return result

        if isinstance(self.headers, (list, tuple, set)):
            result = {}
            for key in self.headers:
                if key in combined:
                    result[key] = combined[key]
            return result

        return combined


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
        "noun": "noun example",
        "verb": "verb example",
        "noun_synonyms": "noun synonym exmple",
        "verb_synonyms": "verb synonym exmple",
    }

    Basically split up the deep nested JSON and return a one level
    dictionary that is easily accessed. Include all of the keys in
    Gemini JSON output, denested of course.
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
