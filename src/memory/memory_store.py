
class MemoryStore:
    def __init__(self):
        self.data = []

    def add(self, item):
        self.data.append(item)

    def get_context(self):
        return "\n".join(self.data[-5:])
