class TimeMap:

    def __init__(self):
        self.timemap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:

        if key not in self.timemap:
            self.timemap[key] = []
        
        self.timemap[key].append([value, timestamp])
       
        

    def get(self, key: str, timestamp: int) -> str:

        if key not in self.timemap:
            return ""

        l, r = 0, len(self.timemap[key]) - 1 

        res = ""

        while l <= r:
            mid = (l + r) // 2    

            if self.timemap[key][mid][1] == timestamp:
                res = self.timemap[key][mid][0]
                break 

            elif self.timemap[key][mid][1] > timestamp:
                r = mid - 1
    
            else:
                l = mid + 1
                res = self.timemap[key][mid][0]
        
        return res
        
