from pathlib import Path

"""
------------------------------------------------------------------------------
    TODO SUMMARY (details are in the docstrings below):
    TODO 1: class FilePath             -> Creates and returns a path given the file provided
    TODO 2: class CreateUrl             -> Creates and returns a URL using the API url and word provided
    TODO 3: class ReadApiKey             -> Reads the file provided and returns a clean API key
"""


class FilePath:
    def __init__(self, file) -> None:
        self.file = file

        """Return the full path of `filename` in the same folder as this script.

        A plain "key.env" is RELATIVE: Python looks for it in the current
        working directory, which changes depending on where you run the script
        from. Your program must work even when run from another folder, e.g.
            python "C:/somewhere/else/starter.py"

        TODO: return Path(__file__).resolve().parent / filename
        """

    def get_path(self):
        return Path(__file__).resolve().parent / str(self.file)


class CreateUrl:
    def __init__(self, base, suffix) -> None:
        self.base = base
        self.suffix = suffix

        """
        TODO: Add a function that returns a full url
        """

    def get_url(self):
        base = str(self.base).rstrip("/")
        suffix = str(self.suffix).lstrip("/")
        if not suffix:
            return base
        return f"{base}/{suffix}"


class ReadApiKey:
    def __init__(self, path) -> None:
        self.path = path

        """
        TODO: Add a function that opens, reads a line from a file
        at path and closes the file. The line read needs to be cleaned
        and returned, given its a one line api key in a key.env file.
        """

    def get_key(self):
        with open(self.path, "r", encoding="utf-8") as file:
            try:
                line = file.readline()
            finally:
                file.close()
            return line.strip()
