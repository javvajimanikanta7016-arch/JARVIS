import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from brain.learning_planner import LearningPlanner

planner = LearningPlanner()

print("Before:")
print(planner.current_topic("python"))

planner.complete_current("python")

print("\nAfter:")
print(planner.current_topic("python"))

print("\nProgress:")
print(planner.progress("python"))