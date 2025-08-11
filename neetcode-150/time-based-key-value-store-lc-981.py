class TimeMap:
    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.store:
            self.store[key].append([value, timestamp])
        else:
            self.store[key] = [[value, timestamp]]

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        store_key_data = self.store.get(key, [])
        left, right = 0, len(store_key_data) - 1

        while left <= right:
            mid = (left + right) // 2
            if store_key_data[mid][1] <= timestamp:
                res = store_key_data[mid][0]
                left = mid + 1
            else:
                right = mid - 1

        return res


timeMap = TimeMap()
timeMap.set("love", "high", 10)
timeMap.set("love", "low", 20)
print(timeMap.get("love", 5))
print(timeMap.get("love", 10))
print(timeMap.get("love", 15))
print(timeMap.get("love", 20))
print(timeMap.get("love", 25))
