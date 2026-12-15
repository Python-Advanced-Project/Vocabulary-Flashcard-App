Yes — with dynamic keys you handle them by looping and/or checking the known naming pattern. Every part-of-speech key follows the same format:

- <pos>_definition
- <pos>_synonyms
- <pos>_antonyms
So in the flashcard/UI code you can either iterate everything:
for key, value in parsed.items():
    if key in ("word", "phonetic"):
        continue
    if key.endswith("_definition"):
        ...
    elif key.endswith("_synonyms"):
        ...
    elif key.endswith("_antonyms"):
        ...
or loop through the known part-of-speech order and check if the key exists:
for pos in ParseJSON._POS_ORDER:
    definition_key = f"{pos}_definition"
    if definition_key in parsed:
        print(pos, parsed[definition_key])
I simplified ParseJSON in utils/parser.py back to basic loops/ifs without changing its output or behavior. Tested against hello, run, nonce, Gemini dict/list headers, string JSON sources, bad sources, and API error payloads.
Block-by-block explanation

1. _POS_ORDER
_POS_ORDER = ["noun", "verb", "adverb", "adjective", ...]
This is just the preferred display order. It doesn't limit which parts of speech can appear — it only decides which ones come first when we build the final output dictionary.
2. __init__ and _load_source
def __init__(self, source, headers) -> None:
    self.source = source
    self.headers = headers
source is either a JSON string or an already-parsed Python dictionary/list. headers tells the parser which keys you want and optionally what fallback values to use.
def _load_source(self):
    if isinstance(self.source, str):
        return json.loads(self.source)
    return self.source
If source is a string, turn it into Python data with json.loads. If it's already a dict/list, return it unchanged.
3. _add_unique
def _add_unique(self, items, value):
    if value not in items:
        items.append(value)
A tiny helper used for synonyms and antonyms so the same word doesn't get added twice.
4. _extract_dictionary_fields
This is the dictionary-API-specific part.
Guard checks:
if not isinstance(entry, dict):
    return extracted
if "word" not in entry and "meanings" not in entry:
    return extracted
Only dictionaries containing word or meanings are treated as Dictionary API responses. This is why Gemini responses pass through untouched.
Word and phonetic:
if "word" in entry:
    extracted["word"] = entry["word"]
Then it takes entry["phonetic"] if present. If not, it looks through entry["phonetics"] and grabs the first text field.
Grouping by part of speech:
parts = {}
parts is a temporary dictionary like:
{
    "noun": {"definition": None, "synonyms": [], "antonyms": []},
    "verb": {...},
}
For each meaning in entry["meanings"]:

- Skip anything that isn't a dict.
- Read partOfSpeech, strip whitespace, and lowercase it.
- If that part of speech isn't in parts yet, create its bucket.
- If it already exists, reuse the same bucket — so multiple noun/verb meanings merge instead of overwriting each other.
Definitions, synonyms, antonyms:
For every definition item:
- Keep the first non-empty definition in part["definition"].
- Add every synonym/antonym from the definition level.
- Also add every synonym/antonym from the meaning level.
All synonym/antonym additions use _add_unique, so duplicates are removed.
Examples are deliberately ignored.
Ordering parts of speech:
ordered_positions = []
for pos in self._POS_ORDER:
    if pos in parts:
        ordered_positions.append(pos)
This adds known parts of speech in the preferred order, but only those the API actually returned.
extra_positions = []
for pos in parts:
    if pos not in ordered_positions:
        extra_positions.append(pos)
extra_positions.sort()
ordered_positions.extend(extra_positions)
Any unknown part of speech is added after the known ones, alphabetically.
Flattening:
for pos in ordered_positions:
    part = parts[pos]
    if part["definition"]:
        extracted[pos + "_definition"] = part["definition"]
    extracted[pos + "_synonyms"] = part["synonyms"]
    extracted[pos + "_antonyms"] = part["antonyms"]
Each part of speech becomes flat sibling keys in order, e.g.:
"noun_definition": "...",
"noun_synonyms": [...],
"noun_antonyms": [...],
"verb_definition": "...",
"verb_synonyms": [...],
...
1. parse
data = self._load_source()
Loads JSON if needed.
if isinstance(data, list) and data and isinstance(data[0], dict):
    data = data[0]
if not isinstance(data, dict):
    return {}
The Dictionary API wraps its response in a list [{...}], so this unwraps the first item. If the result still isn't a dictionary, return an empty dict safely.
extracted = self._extract_dictionary_fields(data)
available = dict(data)
available.update(extracted)
available contains both the original data and the cleaned dictionary fields. For Gemini payloads_extract_dictionary_fields returns {}, so available is just the Gemini data.
Dictionary-style headers:
if isinstance(self.headers, dict):
    for key in self.headers:
        if key in available:
            result[key] = available[key]
        else:
            result[key] = self.headers[key]
    for key in extracted:
        if key not in result:
            result[key] = extracted[key]
First, requested headers are copied using fallback values when missing. Then all dynamic extracted part-of-speech keys are added automatically, so you don't have to list noun_definition, verb_synonyms, etc. in advance.
List-style headers:
else:
    for key in self.headers:
        if key in available:
            result[key] = available[key]
If headers are a list, only those requested keys are returned, and missing ones are simply omitted.
Finally return result gives the flat dictionary used by main.py.
