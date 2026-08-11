from brain.knowledge.knowledge_graph import KnowledgeGraph

graph = KnowledgeGraph()

print(graph.next_topics("variables"))
print(graph.previous_topics("operators"))
print(graph.next_topics("loops"))
print(graph.previous_topics("loops"))