"""Manual context extraction diagnostic; not run during test collection."""

if __name__ == "__main__":
    from brain.context_extractor import ContextExtractor
    from brain.context_manager import ContextManager

    print(ContextExtractor().extract("Explain Python", ContextManager()))
