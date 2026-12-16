# Vocabulary Builder and Smart Flashcard App

<!--toc:start-->
- [Vocabulary Builder and Smart Flashcard App](#vocabulary-builder-and-smart-flashcard-app)
  - [Group Members](#group-members)
  - [Concept](#concept)
  - [Python Concepts](#python-concepts)
  - [Tech Stack](#tech-stack)
  - [Setting Up Your Work Environment](#setting-up-your-work-environment)
    - [1. Install Python](#1-install-python)
    - [2. Install the Project Packages](#2-install-the-project-packages)
    - [3. Check Tkinter](#3-check-tkinter)
    - [4. Clone the Repository](#4-clone-the-repository)
    - [5. Add Your Gemini API Key](#5-add-your-gemini-api-key)
    - [6. Run the App](#6-run-the-app)
    - [Everyday Workflow](#everyday-workflow)
    - [Common Problems](#common-problems)
<!--toc:end-->

**Course:** Python Advanced
**Group:** 8

## Group Members

- Elisha Ajayi (Leader)
- Salim Abubakar
- Esther Atayase
- Olajide Ajao
- Umar Ayitogo

## Concept

Build a vocabulary learning application where users can search for a word and get the following:

- Definition
- Phonetics
- Examples
- Synonyms, and
- Antonyms where available.

AI should generate the following:

- Simple explanations
- Example sentences
- Quizzes
- Memory tricks for the word.

The app must also generate flashcards and include a basic spaced-repetition system. Users should be able to do the following:

- Save words
- Review saved flashcards
- Take quizzes, and
- Store their quiz scores locally.

## Python Concepts

- File handling: save flashcards, word lists, and quiz scores.
- Exception handling: handle words not found, empty input, API errors, and file read/write errors.
- Regular expressions: validate word input, remove punctuation, and clean generated sentences.
- OOP: create classes such as Word, Flashcard, DictionaryClient, QuizGenerator, and SpacedRepetitionManager.

## Tech Stack

- Python
- Streamlit or Tkinter
- Requests
- JSON
- Random module
- Date/Time handling
- Gemini API
- Dictionary API

## Setting Up Your Work Environment

This guide assumes you have never run a Python project before. Follow the
steps in order. You only need to do the setup once.

> **Important:** Always open the project **folder** in VS Code
> (`File > Open Folder...`), not just one file. The terminal commands below
> must be run from the folder that contains `main.py`.

### 1. Install Python

1. Go to <https://www.python.org/downloads/> and install **Python 3.10 or
   newer**.
2. On Windows, tick **Add Python to PATH** on the first installer screen.
3. Open a terminal:
   - Windows: **Command Prompt** or **PowerShell**
   - macOS: **Terminal**
   - Linux: your terminal app
4. Check that Python is installed:

   ```bash
   python --version
   ```

   You should see Python 3.10 or newer.

If `python` is not recognised, try one of these instead:

```bash
python3 --version
```

```bash
py --version
```

Use whichever command works in the rest of this guide.

### 2. Install the Project Packages

The project uses these third-party packages:

- `requests` for the dictionary API
- `google-genai` for the Gemini API
- `pydantic` for the Gemini response schema

Install them with pip:

```bash
python -m pip install --upgrade pip
python -m pip install requests google-genai pydantic
```

If `python` is not recognised, use the same alternative from step 1:

```bash
python3 -m pip install --upgrade pip
python3 -m pip install requests google-genai pydantic
```

or on Windows:

```bash
py -m pip install --upgrade pip
py -m pip install requests google-genai pydantic
```

You do **not** need to create a virtual environment for this project. The
commands above install the packages for your normal Python installation.

### 3. Check Tkinter

Tkinter is the GUI library used by this project. It comes with Python on
Windows and macOS. Check it with:

```bash
python -m tkinter
```

A small window should open. Close it when you are done.

On Linux, if you get an error, install Tkinter with your package manager.
For Ubuntu or Debian:

```bash
sudo apt install python3-tk
```

For Fedora:

```bash
sudo dnf install python3-tkinter
```

### 4. Clone the Repository

1. Open **GitHub Desktop**.
2. Click **File > Clone repository**.
3. Choose the repository from the list, or paste the repository URL.
4. Choose a folder on your computer and click **Clone**.
5. Click **Repository > Open in Visual Studio Code** so the whole project
   folder opens in VS Code.

If you already cloned the repository, open GitHub Desktop and click
**Fetch origin**. If it says **Pull origin**, click that to get the latest
changes before you start working.

### 5. Add Your Gemini API Key

1. In VS Code's file list, create a new file called `key.env` in the same
   folder as `main.py`.
2. Paste your Gemini API key on the first line.
3. Do not add quotes, spaces, or extra text.
4. Save the file.

The `.gitignore` file already ignores `*.env`, so `key.env` will not be
pushed to GitHub. Never share your API key or commit it to the repository.

### 6. Run the App

1. In VS Code, click **Terminal > New Terminal**. The terminal should already
   be inside the project folder.
2. Check that you can see `main.py`:

   ```bash
   ls
   ```

   On Windows you can also use:

   ```bash
   dir
   ```

3. Run the app:

   ```bash
   python main.py
   ```

The app window should open. If you see `ModuleNotFoundError`, run the install
command from step 2 again.

To stop the app, close the window or press `Ctrl+C` in the terminal.

### Everyday Workflow

1. Open GitHub Desktop and click **Fetch origin**.
2. If it says **Pull origin**, click it to get the latest changes.
3. Open the project folder in VS Code.
4. Make your changes and save each file with `Ctrl+S`.
5. Run `python main.py` to check that the app still works.
6. In GitHub Desktop, review the changed files, write a short summary, click
   **Commit to main**, then click **Push origin**.

### Common Problems

| Problem | What to do |
| --- | --- |
| `python: command not found` | Try `python3` or `py` instead. |
| `ModuleNotFoundError: No module named 'requests'` | Run the pip install command from step 2 again. |
| `ModuleNotFoundError: No module named 'tkinter'` | Install Tkinter using the Linux command in step 3. |
| `FileNotFoundError: key.env` | Create `key.env` in the project folder and run the app from that folder. |
| The Gemini call fails | Run `python -m pip install --upgrade google-genai` and check that your API key is correct. |
