class MemoryStore:
    def __init__(self):
        self.last_city = None

    def set_city(self, city: str):
        self.last_city = city

    def get_city(self) -> str:
        return self.last_city or "unknown"

memory_store = MemoryStore()