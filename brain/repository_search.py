from pathlib import Path


class RepositorySearch:

    IGNORED_DIRECTORIES = {
        ".git",
        ".venv",
        "__pycache__",
        "node_modules",
        "dist",
        "build",
    }

    ALLOWED_EXTENSIONS = {
        ".py",
        ".ts",
        ".tsx",
        ".js",
        ".jsx",
        ".css",
        ".json",
        ".md",
        ".txt",
    }

    def __init__(self, project_root=None):

        if project_root is None:
            project_root = (
                Path(__file__).resolve().parent.parent
            )

        self.project_root = Path(
            project_root
        ).resolve()

    # ==================================================
    # FIND FILES
    # ==================================================

    def _iter_files(self):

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

            if path.suffix.lower() not in self.ALLOWED_EXTENSIONS:
                continue

            yield path

    # ==================================================
    # SEARCH FILE PATHS
    # ==================================================

    def search_files(self, query):

        query = query.lower().strip()

        if not query:
            return []

        matches = []

        for path in self._iter_files():

            relative = str(
                path.relative_to(
                    self.project_root
                )
            ).replace("\\", "/")

            if query in relative.lower():

                matches.append(relative)

        return sorted(matches)

    # ==================================================
    # SEARCH FILE CONTENT
    # ==================================================

    def search_content(self, query):

        query = query.lower().strip()

        if not query:
            return []

        matches = []

        for path in self._iter_files():

            try:

                content = path.read_text(
                    encoding="utf-8"
                )

            except (
                UnicodeDecodeError,
                OSError,
            ):

                continue

            if query in content.lower():

                relative = str(
                    path.relative_to(
                        self.project_root
                    )
                ).replace("\\", "/")

                matches.append(relative)

        return sorted(matches)

    # ==================================================
    # READ FILE
    # ==================================================

    def read_file(self, relative_path):

        relative_path = relative_path.replace(
            "\\",
            "/",
        )

        requested = (
            self.project_root / relative_path
        ).resolve()

        try:

            requested.relative_to(
                self.project_root
            )

        except ValueError:

            raise ValueError(
                "Requested file is outside the repository."
            )

        if not requested.is_file():

            raise FileNotFoundError(
                relative_path
            )

        if requested.suffix.lower() not in self.ALLOWED_EXTENSIONS:

            raise ValueError(
                f"Unsupported file type: {requested.suffix}"
            )

        return requested.read_text(
            encoding="utf-8"
        )

    # ==================================================
    # SEARCH
    # ==================================================

    def search(self, query):

        return {
            "query": query,
            "file_matches": self.search_files(query),
            "content_matches": self.search_content(query),
        }