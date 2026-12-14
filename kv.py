class KeyValueStore:
    """In-memory key-value store for the merge conflict exercise."""

    def __init__(self):
        self.data = {}

    def set(self, key, value):
        self.data[key] = value

    def get(self, key, default=None):
        if key in self.data:
            return self.data[key]
        if default is None:
            raise KeyError(key)
        return default

    def delete(self, key):
        self.data.pop(key, None)
