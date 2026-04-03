from config import MEMORY_WINDOW

class GlobalMemory:
    def __init__(self):
        self.history = []

    def add(self, speaker, text):
        self.history.append({
            "speaker": speaker,
            "text": text
        })

    def get_recent(self):
        return self.history[-MEMORY_WINDOW:]

memory = GlobalMemory()