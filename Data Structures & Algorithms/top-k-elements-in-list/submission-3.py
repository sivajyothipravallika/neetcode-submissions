class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        n = 0

        for num in nums:
            frequency[num] = frequency[num] + 1 if num in frequency else 1
            n += 1

        buckets = []
        i = 0

        while i <= n:
            buckets += [[]]
            i += 1

        for key in frequency:
            buckets[frequency[key]] += [key]

        result = []
        i = n

        while i > 0:
            for num in buckets[i]:
                result += [num]
                k -= 1

                if k == 0:
                    return result

            i -= 1