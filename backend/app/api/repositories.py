from fastapi import APIRouter

from app.services.git_service import GitService
from app.services.file_scanner import FileScanner
from app.parsers.python_parser import PythonParser

router = APIRouter(prefix="/repositories", tags=["Repositories"])


@router.post("/")
def analyze_repository(payload: dict):

    git_service = GitService()
    scanner = FileScanner()
    parser = PythonParser()

    repo_path = git_service.clone_repository(payload["repo_url"])

    files = scanner.scan(repo_path)

    parsed = []

    for file in files:

        if file.suffix == ".py":

            parsed.append(
                {
                    "file": str(file.relative_to(repo_path)),
                    "analysis": parser.parse(file)
                }
            )

    return {
        "repository": payload["repo_url"],
        "python_files": len(parsed),
        "analysis": parsed
    }