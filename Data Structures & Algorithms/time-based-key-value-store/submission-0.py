class TimeMap:

    def __init__(self):
        self.dict = {}
        self.recent = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if not key in self.recent:
            self.recent[key] = timestamp
        else:
            if self.recent[key] < timestamp:
                self.recent[key] = timestamp
        self.dict[key+"_"+str(timestamp)] = value

        

    def get(self, key: str, timestamp: int) -> str:
        if not key+"_"+str(timestamp) in self.dict:
            if key in self.recent:
                if self.recent[key] < timestamp:
                    return self.dict[key+"_"+str(self.recent[key])]
            for i in range(timestamp-1,0,-1):
                if key+"_"+str(i) in self.dict:
                    return self.dict[key+"_"+str(i)]
            return ""
        return self.dict[key+"_"+str(timestamp)]

                
        
