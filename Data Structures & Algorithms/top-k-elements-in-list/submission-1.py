class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        for num in nums:
            frequency[num] = frequency.get(num,0) + 1
        result = []
        for _ in range(k):
            key = max(frequency, key=frequency.get)
            result.append(key)
            del frequency[key]
        return result