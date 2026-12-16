"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: QuizGUI.create_frame      -> Builds and returns the quiz frame.
    TODO 2: QuizGUI.start_quiz        -> Starts a new quiz from a list of questions.
    TODO 3: QuizGUI._show_question    -> Displays the current question and options.
    TODO 4: QuizGUI._submit_answer    -> Checks the answer and moves to the next question.
    TODO 5: QuizGUI._finish_quiz      -> Shows the final score and calls on_finish.

    This screen only runs the quiz. It does not generate questions and it does
    not write the score to the save file.
"""

import tkinter as tk


class QuizGUI:
    """
    What this class is for
    ----------------------
    This class shows quiz questions and lets the user pick one answer per
    question. At the end it shows the score and calls an optional callback so
    main.py can save that score.

    The questions come from Gemini through ParseJSON. Each question is a
    dictionary shaped like this:

        {
            "question": "What does 'run' mean?",
            "options": ["To move quickly", "To sleep", "To eat"],
            "answer": 0
        }

    "answer" is a zero-based index into the "options" list. Index 0 means the
    first option is correct.

    Keep it simple:
    - Do not call Gemini here.
    - Do not save the score here directly. Call self.on_finish instead.
    - Use only tkinter. No extra imports.

    How it will be used later
    -------------------------
    quiz = QuizGUI(root, on_finish=handle_quiz_finish)
    base_gui.add_frame(quiz.create_frame())
    quiz.start_quiz(parsed_gemini_details["questions"])
    """

    def __init__(self, root, on_finish=None) -> None:
        self.root = root
        self.on_finish = on_finish

        self.frame = None
        self.question_label = None
        self.options_frame = None
        self.next_button = None
        self.score_label = None

        self.questions = []
        self.current_index = 0
        self.score = 0
        self.selected_option = tk.IntVar(master=self.root, value=-1)

    def create_frame(self) -> list[tk.Frame]:
        """
        TODO 1: Build the quiz frame and return it.

        Steps:
        1. Create the outer frame:
               self.frame = tk.Frame(self.root)
        2. Create the question label:
               self.question_label = tk.Label(
                   self.frame,
                   text="Quiz",
                   wraplength=520,
                   justify=tk.LEFT,
               )
           Pack it at the top with pady=8.
        3. Create the options frame:
               self.options_frame = tk.Frame(self.frame)
           Pack it with fill=tk.X and pady=8.
        4. Create the Next button:
               self.next_button = tk.Button(
                   self.frame,
                   text="Next",
                   command=self._submit_answer,
               )
           Pack it with pady=8.
        5. Create the score label:
               self.score_label = tk.Label(self.frame, text="Score: 0")
           Pack it at the bottom with pady=8.
        6. Do not pack self.frame here. Return it in a list:
               return [self.frame]

        Beginner tip:
        The radio buttons for the options are created in _show_question(),
        not here, because they change for every question.
        """
        pass

    def start_quiz(self, questions):
        """
        TODO 2: Start a new quiz from a list of questions.

        Steps:
        1. If self.question_label is None, return. This means create_frame()
           has not been called yet.
        2. Store the list:
               self.questions = questions
        3. Reset the counters:
               self.current_index = 0
               self.score = 0
        4. If the list is empty, show "No quiz questions available." in the
           question label and return.
        5. Clear any old score text:
               self.score_label.config(text="Score: 0")
        6. Call self._show_question() to display the first question.
        """
        pass

    def _show_question(self):
        """
        TODO 3: Display the current question and its options.

        Steps:
        1. If self.current_index is past the end of self.questions, call
           self._finish_quiz() and return.
        2. Get the current question:
               question = self.questions[self.current_index]
        3. Read the values safely:
               question_text = question.get("question", "")
               options = question.get("options", [])
        4. Update the question label:
               self.question_label.config(
                   text="Question "
                   + str(self.current_index + 1)
                   + " of "
                   + str(len(self.questions))
                   + ": "
                   + question_text
               )
        5. Remove the old option buttons:
               for child in self.options_frame.winfo_children():
                   child.destroy()
        6. Reset the selected answer so nothing is chosen yet:
               self.selected_option.set(-1)
        7. Create one radio button per option:
               for index, option in enumerate(options):
                   button = tk.Radiobutton(
                       self.options_frame,
                       text=option,
                       variable=self.selected_option,
                       value=index,
                   )
                   button.pack(anchor="w")
        8. Update the score label:
               self.score_label.config(text="Score: " + str(self.score))
        9. Make sure the Next button is enabled:
               self.next_button.config(state=tk.NORMAL)

        Beginner tip:
        The "value=index" part is important. It stores the option's position,
        which is what "answer" in the question dictionary refers to.
        """
        pass

    def _submit_answer(self):
        """
        TODO 4: Check the current answer and move on.

        Steps:
        1. If there are no questions, return.
        2. If self.current_index is past the end, return.
        3. Read the selected option:
               selected = self.selected_option.get()
        4. If selected is -1, the user has not picked an answer. Show
           "Choose an option first." in the score label and return.
        5. Get the current question:
               question = self.questions[self.current_index]
        6. Get the correct answer index safely:
               correct = question.get("answer", -1)
        7. If selected == correct, add one to the score:
               self.score = self.score + 1
        8. Move to the next question:
               self.current_index = self.current_index + 1
        9. Call self._show_question().

        Do not show "correct" or "wrong" after every question. Keep this first
        version simple: the final score is enough.
        """
        pass

    def _finish_quiz(self):
        """
        TODO 5: Show the final score and call the callback.

        Steps:
        1. Work out the total:
               total = len(self.questions)
        2. Update the question label:
               self.question_label.config(text="Quiz complete!")
        3. Remove the remaining option buttons:
               for child in self.options_frame.winfo_children():
                   child.destroy()
        4. Show the final score:
               self.score_label.config(
                   text="You scored " + str(self.score) + " out of " + str(total) + "."
               )
        5. Disable the Next button:
               self.next_button.config(state=tk.DISABLED)
        6. If self.on_finish is not None, call:
               self.on_finish(self.score, total)

        main.py will use that score and total to build the save dictionary and
        call SaveDetails.save_score().
        """
        pass


"""
    CONNECTING IT TO THE APP LATER

    When this screen is done, add QuizGUI to gui/__init__.py so main.py can
    use gui.QuizGUI, the same way BaseGUI, CardGUI, and EntryGUI are listed
    there.

    For this task, do not edit main.py or gui/__init__.py yet.
"""
