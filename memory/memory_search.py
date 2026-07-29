class MemorySearch:

    def find_best_match(self, query, memories):

        best_score = 0
        best_memory = None
        for memory in memories:
            query_words = query.lower().split()

            key_words = memory["key"].replace("_"," ").lower().split()

            value_words = str(memory["value"]).lower().split()

            memory_words = key_words + value_words

            score = 0
            for word in query_words:
                if word in memory_words:
                    score += 1

            if score > best_score:
                best_score = score
                best_memory = memory
        if best_memory is None:
            return None

        print("Query:", query)
        print("Best Score:", best_score)
        print("Best Memory:", best_memory)

        return best_memory    




