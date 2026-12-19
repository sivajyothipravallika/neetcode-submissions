class MyHashSet:
    def __init__(self):
        self.buckets = [[] for _ in range(1009)]

    def _get_bucket(self, key: int) -> list:
        return self.buckets[key % len(self.buckets)]

    def add(self, key: int) -> None:
        bucket = self._get_bucket(key)
        if key not in bucket:
            bucket.append(key)

    def remove(self, key: int) -> None:
        bucket = self._get_bucket(key)
        if key in bucket:
            bucket.remove(key)

    def contains(self, key: int) -> bool:
        return key in self._get_bucket(key)
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)