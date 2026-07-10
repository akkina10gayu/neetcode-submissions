class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.recent = deque()

    def get(self, key: int) -> int:
        if key in self.cache:
            self.recent.remove(key)
            self.recent.append(key)
            return self.cache[key]
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key] = value
            self.recent.remove(key)
            self.recent.append(key)
        else:
            if len(self.recent) < self.capacity:
                self.cache[key] = value
                self.recent.append(key)
            else:
                rem_key = self.recent.popleft()
                del self.cache[rem_key]
                self.recent.append(key)
                self.cache[key] = value
        
