from pathlib import Path

SUPPORTED_EXTENSIONS = {
    ".py",
    ".js",
    ".ts",
    ".tsx",
    ".java",
    ".cpp"
}

IGNORED_DIRECTORIES = {
    ".git",
    "node_modules",
    "__pycache__",
    "venv",
    ".venv",
    "dist",
    "build"
}


class FileScanner:

    def scan(self, repository_path: Path):

        files = []

        for file in repository_path.rglob("*"):

            if not file.is_file():
                continue

            if any(part in IGNORED_DIRECTORIES for part in file.parts):
                continue

            if file.suffix.lower() not in SUPPORTED_EXTENSIONS:
                continue

            files.append(file)

        return files