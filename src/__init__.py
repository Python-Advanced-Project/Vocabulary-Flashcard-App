# Public API for the src package. Importing from here lets main.py use
# src.DictionaryAPI and src.GeminiAPI without knowing the individual module
# file names.
__all__ = ["DictionaryAPI", "GeminiAPI"]

from .dictionary import DictionaryAPI
from .gemini import GeminiAPI
