class TimeMap:

    def __init__(self):
        self.timemap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timemap:
            self.timemap[key] = {}
        self.timemap[key][timestamp] = value

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.timemap:
            return ""
        else:
            if timestamp in self.timemap[key]:
                return self.timemap[key][timestamp]
            else:
                key_list = list(self.timemap[key].keys())
                l, r = 0, len(key_list)-1
                while l <= r:
                    mid = (l+r)//2
                    if key_list[mid] > timestamp:
                        r = mid - 1
                    else:
                        l = mid + 1
                if r<0:
                    return ""
                return self.timemap[key][key_list[r]]
