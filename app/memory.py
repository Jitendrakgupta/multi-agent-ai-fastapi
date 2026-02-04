class Memory:
    def __init__(self):
        self.results = []

    def add(self, result):
        self.results.append(result)

    def get_context(self):
        return "\n".join(self.results)
