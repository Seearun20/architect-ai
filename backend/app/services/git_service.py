from pathlib import Path
from git import Repo
import shutil
import uuid

REPO_STORAGE = Path("storage/repos")
REPO_STORAGE.mkdir(parents=True, exist_ok=True)


class GitService:

    def clone_repository(self, repo_url: str) -> Path:
        repo_name = uuid.uuid4().hex
        destination = REPO_STORAGE / repo_name

        Repo.clone_from(repo_url, destination)

        return destination

    def delete_repository(self, path: Path):
        if path.exists():
            shutil.rmtree(path)