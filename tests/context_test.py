from brain.context_manager import ContextManager


context = ContextManager()

context.start_new_topic("Python")
context.set_subtopic("Decorators")

print(context.get_topic())
print(context.get_subtopic())
print(context.get_recent())