import tkinter as tk


class QuizGUI:
    """Run a multiple-choice quiz from a list of question dictionaries.

    Each question looks like:
        {"question": "...", "options": ["...", "...", "..."], "answer": 0}

    "answer" is the zero-based index of the correct option. This screen only
    displays and scores the quiz; main.py supplies the questions and saves the
    final score through the on_finish callback.
    """

    def __init__(self, root, on_finish=None) -> None:
        self.root = root
        # on_finish(score, total) is called at the end so main.py can save it.
        self.on_finish = on_finish

        # Widgets are created in create_frame(); None means "not built yet".
        self.frame = None
        self.question_label = None
        self.options_frame = None
        self.next_button = None
        self.score_label = None

        self.questions = []
        self.current_index = 0
        self.score = 0
        # One shared IntVar for all radio buttons on the current question.
        # -1 means the user has not selected an option yet.
        self.selected_option = tk.IntVar(master=self.root, value=-1)

    def create_frame(self) -> list[tk.Frame]:
        # Main quiz frame.
        self.frame = tk.Frame(self.root)
        self.question_label = tk.Label(
            # Wrap long questions so they stay inside the window.
            self.frame, text="Quiz", wraplength=520, justify=tk.LEFT
        )
        self.question_label.pack(padx=12, pady=8)

        # Options frame: radio buttons are destroyed and rebuilt per question.
        self.options_frame = tk.Frame(self.frame)
        self.next_button = tk.Button(
            self.frame, text="Next", command=self._submit_answer
        )
        self.next_button.pack(padx=12, pady=8, fill=tk.X)
        self.options_frame.pack(fill=tk.X, padx=12, pady=8)

        # Score label.
        self.score_label = tk.Label(self.frame, text="Score: 0")
        self.score_label.pack(padx=12, pady=8)

        return [self.frame]

    def start_quiz(self, questions):
        """Reset the quiz state and show the first question."""
        # Ignore the call if create_frame() has not been called yet.
        if self.question_label is None:
            return

        self.questions = questions
        self.current_index = 0
        self.score = 0

        if not self.questions:
            # No saved questions yet: show a clear message and disable Next.
            self.question_label.config(text="No quiz questions available")
            self.score_label.config(text="Score: 0")

            # Remove any option buttons left over from a previous quiz.
            for child in self.options_frame.winfo_children():
                child.destroy()

            self.next_button.config(state=tk.DISABLED)
            return

        self.score_label.config(text="Score: 0")
        self._show_question()

    def _show_question(self):
        """Display the current question and its option radio buttons."""
        # Reaching the end means the quiz is finished.
        if self.current_index >= len(self.questions):
            self._finish_quiz()
            return

        question = self.questions[self.current_index]
        # Default to an empty list if a saved question has no options.
        options = question.get("options", [])

        self.question_label.config(
            text="Question "
            + str(self.current_index + 1)
            + " of "
            + str(len(self.questions))
            + "\n"
            + question["question"]
        )

        # Destroy the previous question's option widgets so they do not stack.
        for child in self.options_frame.winfo_children():
            child.destroy()

        # Reset selection so the user must choose an option for this question.
        self.selected_option.set(-1)

        for index, option in enumerate(options):
            # value=index stores the option's zero-based position, which is
            # exactly what the question's "answer" field refers to.
            button = tk.Radiobutton(
                self.options_frame,
                text=option,
                variable=self.selected_option,
                value=index,
            )
            button.pack(anchor="w")

        self.score_label.config(text="Score: " + str(self.score))
        self.next_button.config(state=tk.NORMAL)

    def _submit_answer(self):
        """Score the selected option and move to the next question."""
        # Guard against clicks when there is no active question.
        if not self.questions:
            return
        if self.current_index >= len(self.questions):
            return

        selected = self.selected_option.get()

        # -1 means nothing is selected; ask the user to choose before advancing.
        if selected == -1:
            self.score_label.config(text="Choose an option first.")
            return

        question = self.questions[self.current_index]
        # Default -1 cannot match a valid option index, so malformed questions
        # simply count as wrong instead of raising an error.
        correct = question.get("answer", -1)

        if selected == correct:
            self.score += 1

        self.current_index += 1
        # This shows the next question, or finishes if we just answered the last.
        self._show_question()

    def _finish_quiz(self):
        """Show the final score and pass it to the on_finish callback."""
        total = len(self.questions)

        self.question_label.config(text="Quiz complete!")

        # Remove the last question's options.
        for child in self.options_frame.winfo_children():
            child.destroy()

        self.score_label.config(
            text="You scored " + str(self.score) + " out of " + str(total) + "."
        )

        self.next_button.config(state=tk.DISABLED)

        # Let main.py decide how to save the score; this class does not write
        # to save.json directly.
        if self.on_finish is not None:
            self.on_finish(self.score, total)
