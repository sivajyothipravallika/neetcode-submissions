class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        for num in nums:
            if num in frequency:
                frequency[num] += 1
            else:
                frequency[num] = 1
        
        result = []

        while k > 0:
            max_count = 0
            max_key = None

            for key in frequency:
                if frequency[key] > max_count:
                    max_count = frequency[key]
                    max_key = key
            result += [max_key]
            del frequency[max_key]
            k -= 1
        return result