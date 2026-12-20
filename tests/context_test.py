"""Manual diagnostic; not run during automated test collection."""

if __name__ == "__main__":
    from brain.context_manager import ContextManager


    context = ContextManager()

    context.start_new_topic("Python")
    context.set_subtopic("Decorators")

    print(context.get_topic())
    print(context.get_subtopic())
    print(context.get_recent())
