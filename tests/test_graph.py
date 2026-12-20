"""Manual diagnostic; not run during automated test collection."""

if __name__ == "__main__":
    from brain.knowledge.knowledge_graph import KnowledgeGraph

    graph = KnowledgeGraph()

    print(graph.next_topics("variables"))
    print(graph.previous_topics("operators"))
    print(graph.next_topics("loops"))
    print(graph.previous_topics("loops"))
