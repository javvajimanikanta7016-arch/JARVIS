from pathlib import Path
import subprocess


class RepositoryKnowledge:

    IGNORED_DIRECTORIES = {
        ".git",
        ".venv",
        "__pycache__",
        "node_modules",
    }

    def __init__(self, project_root=None):

        if project_root is None:
            project_root = Path(__file__).resolve().parent.parent

        self.project_root = Path(project_root).resolve()

    # ==================================================
    # FILE MAP
    # ==================================================

    def get_files(self):

        files = []

        for path in self.project_root.rglob("*"):

            if not path.is_file():
                continue

            relative = path.relative_to(
                self.project_root
            )

            if any(
                part in self.IGNORED_DIRECTORIES
                for part in relative.parts
            ):
                continue

            files.append(
                str(relative).replace("\\", "/")
            )

        return sorted(files)

    # ==================================================
    # PROJECT ROOT
    # ==================================================

    def get_project_root(self):

        return str(self.project_root)

    # ==================================================
    # GIT FIRST COMMIT
    # ==================================================

    def get_birth_date(self):

        try:

            result = subprocess.run(
                [
                    "git",
                    "log",
                    "--reverse",
                    "--format=%ad",
                    "--date=format:%d %B %Y",
                ],
                cwd=self.project_root,
                capture_output=True,
                text=True,
                check=True,
            )

            lines = [
                line.strip()
                for line in result.stdout.splitlines()
                if line.strip()
            ]

            if lines:
                return lines[0]

        except (
            subprocess.SubprocessError,
            FileNotFoundError,
        ):
            pass

        return None

    # ==================================================
    # LATEST COMMIT
    # ==================================================

    def get_latest_commit(self):

        try:

            result = subprocess.run(
                [
                    "git",
                    "log",
                    "-1",
                    "--format=%H|%ad|%s",
                    "--date=format:%d %B %Y",
                ],
                cwd=self.project_root,
                capture_output=True,
                text=True,
                check=True,
            )

            output = result.stdout.strip()

            if not output:
                return None

            commit_hash, date, message = output.split(
                "|",
                2,
            )

            return {
                "hash": commit_hash,
                "date": date,
                "message": message,
            }

        except (
            subprocess.SubprocessError,
            FileNotFoundError,
            ValueError,
        ):
            return None

    # ==================================================
    # COMPLETE REPOSITORY INFORMATION
    # ==================================================

    def describe(self):

        return {
            "project_root": self.get_project_root(),
            "birth_date": self.get_birth_date(),
            "latest_commit": self.get_latest_commit(),
            "file_count": len(self.get_files()),
            "files": self.get_files(),
        }