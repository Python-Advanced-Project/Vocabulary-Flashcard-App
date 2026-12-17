# Public API for the gui package. Re-exporting the screen classes here lets
# main.py use gui.SearchGUI, gui.SavedGUI, etc. without importing each module
# file directly.
__all__ = [
    "BaseGUI",
    "CardGUI",
    "EntryGUI",
    "MenuGUI",
    "QuizGUI",
    "SavedGUI",
    "SearchGUI",
]

from .basegui import BaseGUI
from .cardgui import CardGUI
from .entrygui import EntryGUI
from .menugui import MenuGUI
from .quizgui import QuizGUI
from .savedgui import SavedGUI
from .searchgui import SearchGUI
