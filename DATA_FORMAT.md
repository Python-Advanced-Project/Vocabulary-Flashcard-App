# Data Formats

This document describes the data structures and file formats used by the
Vocabulary Builder app, including the files and classes that produce or
consume each format.

## 1. Date and Time Dictionary (`DateTimeDictionary`)

Produced by `utils/dateandtime.py` in `DateAndTime.get_datetime()` and passed
to `utils/parser.py` `ParseToSaveFormat` by `main.py` in
`handle_word_save()` and `handle_score_save()`.

```python
{
    "day": "Monday",
    "date": [dd, mm, yyyy],
    "time": [hh, mm],
}
```

Example:

```json
{
  "day": "Monday",
  "date": [17, 12, 2026],
  "time": [4, 5]
}
```

- `day` is the full weekday name.
- `date` is `[day, month, year]` as integers.
- `time` is `[hour, minute]` in 12-hour format, without seconds.

`ParseToSaveFormat.get_save()` only copies `date` into the save entry wrapper.
`handle_score_save()` also copies `time` into the score's `details`. `day` is
produced by `get_datetime()` but is not written to the save file.

## 2. Free Dictionary API Response (`DictionaryAPIResponse`)

Returned by `src/dictionary.py` `DictionaryAPI.get_response()` as the parsed
JSON response from the Free Dictionary API. `main.py` `handle_search()` passes
this response to `utils/parser.py` `ParseJSON` with `DICTIONARY_HEADERS`.
`main.py` builds the request URL with `utils/cleanup.py` `CreateUrl`.

Raw response example:

```json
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
```

## 3. ParseJSON Headers (`DICTIONARY_HEADERS`, `GEMINI_HEADERS`)

Defined in `main.py` and passed to `utils/parser.py` `ParseJSON(source,
headers)`. When `headers` is a dictionary, its values are used as fallbacks
when a requested key is missing from the source.

```python
DICTIONARY_HEADERS = {
    "word": "",
    "phonetic": "",
}

GEMINI_HEADERS = {
    "explanation": "",
    "examples": [],
    "questions": [],
    "tricks": "",
}
```

- `DICTIONARY_HEADERS` is used in `main.py` `handle_search()` for the
  dictionary API response.
- `GEMINI_HEADERS` is used in `main.py` `handle_gemini()` for the Gemini API
  response.

## 4. Parsed Dictionary Output (`ParsedDictionaryDetails`)

Produced by `utils/parser.py` `ParseJSON.parse()` when parsing the dictionary
API response with `DICTIONARY_HEADERS`. `main.py` `handle_search()` merges it
into the word details returned to the GUI and later saved.

The word, phonetic, and every part of speech's definition/synonyms/antonyms
are flat sibling keys. Parts of speech follow `ParseJSON._POS_ORDER`
(`noun`, `verb`, `adverb`, `adjective`, `exclamation`, `interjection`,
`pronoun`, `preposition`, `conjunction`, `determiner`, `article`, `numeral`,
`particle`), with any unknown parts of speech sorted alphabetically after them.

```json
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
  "adjective_antonyms": ["adjective antonym example"]
}
```

- `<part_of_speech>_definition` is included only when a definition exists.
- `<part_of_speech>_synonyms` and `<part_of_speech>_antonyms` are always
  included as lists for every part of speech returned by the API.
- Duplicate synonyms and antonyms are removed.

## 5. Gemini API Response Schema (`GeminiOutput`)

Defined in `utils/schema.py` by the Pydantic models `GeminiOutput` and
`QuizQuestion`. `src/gemini.py` `GeminiAPI` uses
`GeminiOutput.model_json_schema()` as the response schema and
`GeminiAPI.get_response()` returns the raw JSON text string from Gemini.
`main.py` `handle_gemini()` then passes that string to
`utils/parser.py` `ParseJSON` with `GEMINI_HEADERS`.

Model fields:

```python
class QuizQuestion(BaseModel):
    question: str
    options: list[str]
    answer: int


class GeminiOutput(BaseModel):
    explanation: str
    examples: list[str]
    questions: list[QuizQuestion]
    tricks: str
```

The prompt in `GeminiAPI` requests exactly two example sentences, exactly three
quiz questions, and exactly three options per question, with the correct
option's index randomized for each question.

Example Gemini response:

```json
{
  "explanation": "To move quickly on foot.",
  "examples": [
    "She had to run to catch the bus.",
    "He goes for a run every morning."
  ],
  "questions": [
    {
      "question": "What does 'run' mean?",
      "options": ["To move quickly", "To sleep", "To eat"],
      "answer": 0
    },
    {
      "question": "Which word is closest in meaning to 'run'?",
      "options": ["Walk", "Sprint", "Sit"],
      "answer": 1
    },
    {
      "question": "Choose the sentence that uses 'run' correctly.",
      "options": ["I run to the store.", "I run my lunch.", "I run asleep."],
      "answer": 0
    }
  ],
  "tricks": "Think of a runner sprinting down a track."
}
```

### Quiz Question Dictionary (`QuizQuestion`)

Each item in `questions` is a `QuizQuestion` dictionary:

```json
{
  "question": "What does 'run' mean?",
  "options": ["To move quickly", "To sleep", "To eat"],
  "answer": 0
}
```

- `question` is the quiz question string.
- `options` are the answer choices.
- `answer` is the zero-based index of the correct option in `options`. Index `0`
  means the first option is correct.

Quiz questions are stored inside each saved word's `details.questions`.
`main.py` `get_saved_questions()` collects them from all saved words, and
`gui/quizgui.py` `QuizGUI.start_quiz()`, `_show_question()`, and
`_submit_answer()` display and score them.

## 6. Parsed Gemini Output (`ParsedGeminiDetails`)

Produced by `utils/parser.py` `ParseJSON.parse()` when parsing the Gemini JSON
string with `GEMINI_HEADERS`. It contains the same keys as `GeminiOutput`:

```json
{
  "explanation": "To move quickly on foot.",
  "examples": [
    "She had to run to catch the bus.",
    "He goes for a run every morning."
  ],
  "questions": [
    {
      "question": "What does 'run' mean?",
      "options": ["To move quickly", "To sleep", "To eat"],
      "answer": 0
    }
  ],
  "tricks": "Think of a runner sprinting down a track."
}
```

If a key is missing from the Gemini response, `ParseJSON` uses the fallback
from `GEMINI_HEADERS`: `""` for `explanation` and `tricks`, and `[]` for
`examples` and `questions`.

## 7. Word Details (`WordDetails`)

The flat dictionary shown in search results and saved as the `details` of a
word save entry. It is built by `main.py` `handle_search()`:

1. If the word is already saved, `get_saved_word()` returns the saved
   `details` directly.
2. Otherwise, `handle_search()` merges the parsed Gemini output first and the
   parsed dictionary output second, so dictionary keys win if both outputs
   share a key.

Example:

```json
{
  "word": "run",
  "phonetic": "/rʌn/",
  "noun_definition": "an act or instance of running",
  "noun_synonyms": ["sprint", "dash"],
  "noun_antonyms": ["walk"],
  "verb_definition": "move at a speed faster than a walk",
  "verb_synonyms": ["sprint", "jog"],
  "verb_antonyms": ["walk"],
  "explanation": "To move quickly on foot.",
  "examples": [
    "She had to run to catch the bus.",
    "He goes for a run every morning."
  ],
  "questions": [
    {
      "question": "What does 'run' mean?",
      "options": ["To move quickly", "To sleep", "To eat"],
      "answer": 0
    },
    {
      "question": "Which word is closest in meaning to 'run'?",
      "options": ["Walk", "Sprint", "Sit"],
      "answer": 1
    },
    {
      "question": "Choose the sentence that uses 'run' correctly.",
      "options": ["I run to the store.", "I run my lunch.", "I run asleep."],
      "answer": 0
    }
  ],
  "tricks": "Think of a runner sprinting down a track."
}
```

Used by:

- `main.py` `handle_search()` returns it to `SearchGUI.show_results()`.
- `gui/searchgui.py` `SearchGUI._format_details()` displays it (skipping
  `word`, `phonetic`, `day`, `date`, `time`, and `questions`, which are handled
  separately).
- `gui/cardgui.py` `CardGUI` displays `word`, `phonetic`, `explanation`,
  `*_definition`, `examples`, and `tricks` on the flashcard.
- `gui/savedgui.py` `SavedGUI._build_words()` reads `details.word` and passes
  the full `details` dictionary to `CardGUI` for saved flashcards.
- `main.py` `handle_word_save()` wraps it as the `details` of a word save entry
  via `utils/parser.py` `ParseToSaveFormat`.

## 8. Save File (`save.json`) (`SaveFileData`)

Written by `utils/save.py` `SaveDetails` (`_load_save_file()`,
`_write_save_file()`, `_append_to_section()`, `save_word()`, `save_score()`).
The initial file is created by `main.py` `handle_app_start()`. Read by
`main.py` `load_save_data()`, `get_saved_word()`, and `get_saved_questions()`,
and by `gui/savedgui.py` `SavedGUI._load_save_data()`.

Top-level structure:

```json
{
  "words": [],
  "scores": []
}
```

Full example:

```json
{
  "words": [
    {
      "date": [17, 12, 2026],
      "details": {
        "word": "run",
        "phonetic": "/rʌn/",
        "noun_definition": "an act or instance of running",
        "noun_synonyms": ["sprint", "dash"],
        "noun_antonyms": ["walk"],
        "verb_definition": "move at a speed faster than a walk",
        "verb_synonyms": ["sprint", "jog"],
        "verb_antonyms": ["walk"],
        "explanation": "To move quickly on foot.",
        "examples": [
          "She had to run to catch the bus.",
          "He goes for a run every morning."
        ],
        "questions": [
          {
            "question": "What does 'run' mean?",
            "options": ["To move quickly", "To sleep", "To eat"],
            "answer": 0
          }
        ],
        "tricks": "Think of a runner sprinting down a track."
      }
    }
  ],
  "scores": [
    {
      "date": [17, 12, 2026],
      "details": {
        "score": 8,
        "total": 10,
        "time": [4, 5]
      }
    }
  ]
}
```

### Word Save Entry (`WordSaveEntry`)

Produced by `main.py` `handle_word_save()` using `ParseToSaveFormat(details,
dateandtime).get_save()`, then appended by `SaveDetails.save_word()`.

```json
{
  "date": [17, 12, 2026],
  "details": {}
}
```

- `date` is the `[day, month, year]` list from `DateTimeDictionary`.
- `details` is the full `WordDetails` dictionary.
- `SaveDetails.save_word()` does not save the same word twice; duplicate words
  are matched case-insensitively by `details["word"]`.

### Score Save Entry (`ScoreSaveEntry`)

Produced by `main.py` `handle_score_save()`. It builds the source dictionary
`{"score": score, "total": total, "time": dateandtime["time"]}`, wraps it with
`ParseToSaveFormat`, then appends it with `SaveDetails.save_score()`.

```json
{
  "date": [17, 12, 2026],
  "details": {
    "score": 8,
    "total": 10,
    "time": [4, 5]
  }
}
```

- `date` is the `[day, month, year]` list from `DateTimeDictionary`.
- `details.score` is the number of correct answers.
- `details.total` is the total number of questions in the quiz.
- `details.time` is the `[hour, minute]` list from `DateTimeDictionary`.
- `SaveDetails.save_score()` does not append an identical entry twice.
- `gui/savedgui.py` `SavedGUI._build_scores()` displays `score`, `total`,
  `date`, and `time`, and computes the percentage from `score / total`.

## 9. API Key File (`key.env`)

Read by `main.py` `handle_gemini()` using `utils/cleanup.py` `ReadApiKey`.
`FilePath` resolves the path, and `ReadApiKey.get_key()` reads the first line
and strips whitespace.

```text
YOUR_GEMINI_API_KEY
```

The file contains a single line with the Gemini API key: no quotes, spaces, or
extra text. `main.py` passes the key to `src/gemini.py` `GeminiAPI(word,
api_key)`.
