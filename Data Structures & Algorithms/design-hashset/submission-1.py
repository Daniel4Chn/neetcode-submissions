class MyHashSet:

    def __init__(self):
        self.hashSet = []


    def add(self, key: int) -> None:
        for i in range(len(self.hashSet)):
            if self.hashSet[i] == key:
                return
        self.hashSet.append(key)

    def remove(self, key: int) -> None:
        for i in range(len(self.hashSet)):
            if self.hashSet[i] == key:
                self.hashSet.pop(i)
                return

    def contains(self, key: int) -> bool:
        for i in range(len(self.hashSet)):
            if self.hashSet[i] == key:
                return True
        return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)