from pathlib import Path


class FilePath:
    """Resolve a file name against the current working directory."""

    def __init__(self, file) -> None:
        self.file = file

    def get_path(self):
        # Path.cwd() is the folder the app is launched from. Using pathlib
        # lets callers treat the result as a Path (for example, open() accepts
        # it directly).
        return Path.cwd() / str(self.file)


class CreateUrl:
    """Join a base URL and a suffix without creating double slashes."""

    def __init__(self, base, suffix) -> None:
        self.base = base
        self.suffix = suffix

    def get_url(self):
        # Strip slashes at the join point so inputs like "https://x/" + "/word"
        # still produce one slash, not two.
        base = str(self.base).rstrip("/")
        suffix = str(self.suffix).lstrip("/")
        # If there is no suffix, return the base as-is instead of adding "/".
        if not suffix:
            return base
        return f"{base}/{suffix}"


class ReadApiKey:
    """Read a single-line API key from a text file."""

    def __init__(self, path) -> None:
        self.path = path

    def get_key(self):
        # encoding="utf-8" keeps the read consistent across platforms.
        with open(self.path, "r", encoding="utf-8") as file:
            try:
                # Only the first line is needed because key.env holds one key.
                line = file.readline()
            finally:
                # Explicitly close the file; the with block also guarantees
                # this, but the explicit close makes the intent clear.
                file.close()
            # strip() removes the newline and any accidental surrounding spaces.
            return line.strip()
