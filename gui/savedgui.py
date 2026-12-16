"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: SavedGUI.create_frame      -> Builds and returns the saved items frame.
    TODO 2: SavedGUI.refresh           -> Loads the save file and displays it.
    TODO 3: SavedGUI._load_save_data   -> Reads the JSON save file safely.
    TODO 4: SavedGUI._format_save_data -> Turns the save dictionary into readable text.

    This screen only reads the save file. SaveDetails is still the only class
    that writes to it.
"""

import json
import tkinter as tk

from .cardgui import CardGUI


class SavedGUI:
    """
    What this class is for
    ----------------------
    This class shows everything that has been saved in the JSON save file.
    It does not save anything. SaveDetails handles writing.

    The save file has two lists:
        "words", "scores"

    Flashcards are not saved. They are rebuilt from a saved word's details
    whenever the user clicks a word's Flashcard button.
    """

    BG = "#eef2f6"
    SECTION_BG = "#ffffff"
    BOX_BG = "#f7f9fc"
    TEXT = "#1f2933"
    MUTED = "#9aa5b1"

    def __init__(self, root, save_file) -> None:
        self.root = root
        self.save_file = save_file

        self.frame = None
        self.words_section = None
        self.scores_section = None
        self.words_canvas = None
        self.words_inner = None
        self.scores_canvas = None
        self.scores_inner = None
        self.refresh_button = None
        self.current_save_data = None

    def _clear_children(self, widget):
        for child in widget.winfo_children():
            child.destroy()

    def _create_scrollable(self, parent):
        wrapper = tk.Frame(parent, bg=self.SECTION_BG)
        wrapper.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))

        canvas = tk.Canvas(wrapper, bg=self.SECTION_BG, highlightthickness=0)
        scrollbar = tk.Scrollbar(wrapper, orient="vertical", command=canvas.yview)

        inner = tk.Frame(canvas, bg=self.SECTION_BG)
        window_id = canvas.create_window((0, 0), window=inner, anchor="nw")

        inner.bind(
            "<Configure>",
            lambda event: canvas.configure(scrollregion=canvas.bbox("all")),
        )
        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(window_id, width=event.width),
        )
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        return canvas, inner

    def create_frame(self) -> list[tk.Frame]:
        self.frame = tk.Frame(self.root, bg=self.BG)
        self.frame.rowconfigure(0, weight=1)
        self.frame.columnconfigure(0, weight=1)

        header = tk.Frame(self.frame, bg=self.BG)
        header.grid(row=0, column=0, sticky="nsew")
        header.rowconfigure(1, weight=3)
        header.rowconfigure(3, weight=1)
        header.columnconfigure(0, weight=1)

        top_bar = tk.Frame(header, bg=self.BG)
        top_bar.grid(row=0, column=0, sticky="ew", padx=12, pady=8)

        title = tk.Label(
            top_bar,
            text="Saved Items",
            bg=self.BG,
            fg=self.TEXT,
            font=("Arial", 20, "bold"),
        )
        title.pack(side=tk.LEFT)

        self.refresh_button = tk.Button(
            top_bar,
            text="Refresh",
            command=self.refresh,
        )
        self.refresh_button.pack(side=tk.RIGHT)

        self.words_section = tk.Frame(header, bg=self.SECTION_BG)
        self.words_section.grid(row=1, column=0, sticky="nsew", padx=8)
        words_heading = tk.Label(
            self.words_section,
            text="Words",
            bg=self.SECTION_BG,
            fg=self.TEXT,
            font=("Arial", 14, "bold"),
            anchor="w",
        )
        words_heading.pack(fill=tk.X, padx=8, pady=(8, 4))
        self.words_canvas, self.words_inner = self._create_scrollable(
            self.words_section
        )

        self.scores_section = tk.Frame(header, bg=self.SECTION_BG)
        self.scores_section.grid(row=3, column=0, sticky="nsew", padx=8)
        scores_heading = tk.Label(
            self.scores_section,
            text="Scores",
            bg=self.SECTION_BG,
            fg=self.TEXT,
            font=("Arial", 14, "bold"),
            anchor="w",
        )
        scores_heading.pack(fill=tk.X, padx=8, pady=(8, 4))
        self.scores_canvas, self.scores_inner = self._create_scrollable(
            self.scores_section
        )

        self.refresh()
        return [self.frame]

    def _format_date(self, date_value):
        if isinstance(date_value, list) and len(date_value) == 3:
            day, month, year = date_value
            return str(day).zfill(2) + "/" + str(month).zfill(2) + "/" + str(year)
        return str(date_value)

    def _show_flashcard(self, details):
        CardGUI(self.root, details).open_flashcard()

    def _build_words(self, words):
        self._clear_children(self.words_inner)

        for column in range(3):
            self.words_inner.columnconfigure(column, weight=1)

        if not words:
            empty_label = tk.Label(
                self.words_inner,
                text="Nothing saved yet.",
                bg=self.SECTION_BG,
                fg=self.MUTED,
                font=("Arial", 11),
            )
            empty_label.grid(row=0, column=0, padx=8, pady=8, sticky="w")
            return

        # Read from the back so the newest saves appear first.
        recent_first = list(reversed(words))
        for index, entry in enumerate(recent_first):
            if not isinstance(entry, dict):
                continue

            details = entry.get("details", {})
            if not isinstance(details, dict):
                details = {}

            box = tk.Frame(
                self.words_inner,
                bg=self.BOX_BG,
                relief=tk.GROOVE,
                bd=1,
                padx=12,
                pady=10,
            )
            box.grid(
                row=index // 3,
                column=index % 3,
                padx=6,
                pady=6,
                sticky="nsew",
            )

            word_label = tk.Label(
                box,
                text=str(details.get("word", "Unknown word")),
                bg=self.BOX_BG,
                fg=self.TEXT,
                font=("Arial", 15, "bold"),
                anchor="w",
            )
            word_label.pack(fill=tk.X)

            date_label = tk.Label(
                box,
                text="Saved " + self._format_date(entry.get("date", "")),
                bg=self.BOX_BG,
                fg=self.MUTED,
                font=("Arial", 9),
                anchor="w",
            )
            date_label.pack(fill=tk.X, pady=(0, 6))

            card_button = tk.Button(
                box,
                text="Flashcard",
                command=lambda item=details: self._show_flashcard(item),
            )
            card_button.pack(anchor="e")

    def _build_scores(self, scores):
        self._clear_children(self.scores_inner)
        self.scores_inner.columnconfigure(0, weight=1)

        if not scores:
            empty_label = tk.Label(
                self.scores_inner,
                text="No scores saved yet.",
                bg=self.SECTION_BG,
                fg=self.MUTED,
                font=("Arial", 11),
            )
            empty_label.grid(row=0, column=0, padx=8, pady=8, sticky="w")
            return

        recent_first = list(reversed(scores))
        for index, entry in enumerate(recent_first):
            if not isinstance(entry, dict):
                continue

            details = entry.get("details", {})
            if not isinstance(details, dict):
                details = {}

            score = details.get("score", 0)
            total = details.get("total", 0)
            try:
                percentage = round((score / total) * 100) if total else 0
            except TypeError:
                percentage = 0

            row = tk.Frame(
                self.scores_inner,
                bg=self.BOX_BG,
                relief=tk.GROOVE,
                bd=1,
                padx=12,
                pady=6,
            )
            row.grid(row=index, column=0, padx=6, pady=4, sticky="ew")

            score_label = tk.Label(
                row,
                text=str(score) + "/" + str(total) + "  (" + str(percentage) + "%)",
                bg=self.BOX_BG,
                fg=self.TEXT,
                font=("Arial", 12, "bold"),
                anchor="w",
            )
            score_label.pack(side=tk.LEFT)

            date_label = tk.Label(
                row,
                text=self._format_date(entry.get("date", "")),
                bg=self.BOX_BG,
                fg=self.MUTED,
                font=("Arial", 9),
                anchor="e",
            )
            date_label.pack(side=tk.RIGHT)

    def refresh(self):
        self.current_save_data = self._load_save_data()

        if self.words_inner is None or self.scores_inner is None:
            return

        self._build_words(self.current_save_data.get("words", []))
        self._build_scores(self.current_save_data.get("scores", []))

    def _load_save_data(self):
        try:
            with open(self.save_file, "r", encoding="utf-8") as file:
                save_data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return {
                "words": [],
                "scores": [],
            }

        if not isinstance(save_data, dict):
            return {
                "words": [],
                "scores": [],
            }

        words = save_data.get("words", [])
        scores = save_data.get("scores", [])
        if not isinstance(words, list):
            words = []
        if not isinstance(scores, list):
            scores = []

        return {
            "words": words,
            "scores": scores,
        }

    def _format_save_data(self, save_data):
        if not isinstance(save_data, dict):
            return "Nothing saved yet."

        lines = []
        for section_name in ["words", "scores"]:
            lines.append(section_name.title())
            items = save_data.get(section_name, [])
            if not items:
                lines.append("  (empty)")
                continue
            for item in items:
                lines.append(json.dumps(item, indent=2))

        if not lines:
            return "Nothing saved yet."
        return "\n".join(lines)
