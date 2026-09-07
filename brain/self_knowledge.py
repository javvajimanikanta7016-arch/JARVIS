from brain.jarvis_architecture import ARCHITECTURE
from brain.project_identity import PROJECT_IDENTITY
from brain.repository_knowledge import RepositoryKnowledge


class SelfKnowledge:

    def __init__(self):

        self.identity = PROJECT_IDENTITY
        self.architecture = ARCHITECTURE
        self.repository = RepositoryKnowledge()

    def get_identity(self):

        return self.identity

    def get_birth_date(self):

        birth_date = self.repository.get_birth_date()

        return (
            birth_date
            or self.identity["birth_date"]
        )

    def get_architecture(self):

        return self.architecture

    def get_repository(self):

        return self.repository.describe()

    def describe(self):

        return {
            "identity": self.identity,
            "architecture": self.architecture,
            "repository": self.get_repository(),
        }