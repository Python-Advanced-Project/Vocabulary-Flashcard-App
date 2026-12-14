"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class ParseJSON         -> Returns a dictionary containing the wanted information in headers.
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
