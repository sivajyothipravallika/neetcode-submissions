class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        values = set(nums)
        longest = 0

        for num in values:
            if num - 1 in values:
                continue

            end = num
            while end + 1 in values:
                end += 1

            longest = max(longest, end - num + 1)

        return longest
                
