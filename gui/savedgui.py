import json
import tkinter as tk

from .cardgui import CardGUI


class SavedGUI:
    """Display saved words and quiz scores from save.json.

    This screen only reads the save file. Saving is still handled by
    SaveDetails, and flashcards are rebuilt from a saved word's details.
    """

    # Shared colours keep the two sections visually consistent.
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
        # Destroy old widgets before rebuilding so refresh does not create
        # duplicate rows on top of the previous ones.
        for child in widget.winfo_children():
            child.destroy()

    def _create_scrollable(self, parent):
        """Create a vertically scrollable frame using a Canvas.

        Tkinter frames do not scroll by themselves. The common pattern is a
        Canvas containing an inner Frame plus a Scrollbar linked to the Canvas.
        Returns (canvas, inner_frame) so callers can add widgets to inner_frame.
        """
        wrapper = tk.Frame(parent, bg=self.SECTION_BG)
        wrapper.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))

        canvas = tk.Canvas(wrapper, bg=self.SECTION_BG, highlightthickness=0)
        scrollbar = tk.Scrollbar(wrapper, orient="vertical", command=canvas.yview)

        inner = tk.Frame(canvas, bg=self.SECTION_BG)
        window_id = canvas.create_window((0, 0), window=inner, anchor="nw")

        # When the inner frame changes size, update the scrollable area.
        inner.bind(
            "<Configure>",
            lambda event: canvas.configure(scrollregion=canvas.bbox("all")),
        )
        # When the canvas changes width, stretch the inner frame to match so
        # rows fill the available width.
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
        # Give the words area three times the height of the scores area.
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

        # Words section.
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

        # Scores section.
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

        # Load and display existing saves immediately.
        self.refresh()
        return [self.frame]

    def _format_date(self, date_value):
        # Saved dates are [day, month, year] lists. zfill(2) gives "05/03/2026".
        if isinstance(date_value, list) and len(date_value) == 3:
            day, month, year = date_value
            return str(day).zfill(2) + "/" + str(month).zfill(2) + "/" + str(year)
        # Fall back to plain text if the save file contains something else.
        return str(date_value)

    def _format_time(self, time_value):
        # Saved times are [hour, minute] lists. Return "" for invalid/missing
        # values so callers can simply skip showing a time.
        if isinstance(time_value, list) and len(time_value) == 2:
            hour, minute = time_value
            return str(hour).zfill(2) + ":" + str(minute).zfill(2)
        return ""

    def _show_flashcard(self, details):
        # Rebuild a flashcard on demand from the saved word details.
        CardGUI(self.root, details).open_flashcard()

    def _build_words(self, words):
        """Create one box per saved word in a three-column grid."""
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

        # Entries are appended when saved, so reading from the back shows the
        # newest saves first.
        recent_first = list(reversed(words))
        for index, entry in enumerate(recent_first):
            # Skip malformed entries so one bad record does not break the list.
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
            # index // 3 gives the row and index % 3 gives the column, laying
            # out three cards per row.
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
                # Default argument item=details captures this loop iteration's
                # details. Without it, every button would use the last word.
                command=lambda item=details: self._show_flashcard(item),
            )
            card_button.pack(anchor="e")

    def _build_scores(self, scores):
        """Create one row per saved quiz score."""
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

        # Newest scores first, matching the words section.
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
                # Avoid dividing by zero when total is 0 or missing.
                percentage = round((score / total) * 100) if total else 0
            except TypeError:
                # Hand-edited save files might have non-numeric values.
                percentage = 0

            date_text = self._format_date(entry.get("date", ""))
            time_text = self._format_time(details.get("time", []))
            # Only prepend the time when it exists.
            if time_text:
                date_text = time_text + " " + date_text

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
        """Reload save.json and rebuild both sections."""
        self.current_save_data = self._load_save_data()

        # create_frame() calls refresh() after building the inner frames. If
        # refresh() is called before that, there is nowhere to draw yet.
        if self.words_inner is None or self.scores_inner is None:
            return

        self._build_words(self.current_save_data.get("words", []))
        self._build_scores(self.current_save_data.get("scores", []))

    def _load_save_data(self):
        """Read save.json safely and always return a words/scores dictionary."""
        try:
            with open(self.save_file, "r", encoding="utf-8") as file:
                save_data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            # Missing or broken save file: show an empty saved-items screen.
            return {
                "words": [],
                "scores": [],
            }

        if not isinstance(save_data, dict):
            return {
                "words": [],
                "scores": [],
            }

        # Guard against malformed sections so the GUI loops always get lists.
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
