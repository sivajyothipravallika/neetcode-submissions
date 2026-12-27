class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        nums.sort()
        longest = streak = 1
        previous = nums[0]

        for num in nums[1:]:
            if num == previous:
                continue

            if num == previous + 1:
                streak += 1
            else:
                streak = 1

            longest = max(longest, streak)
            previous = num

        return longest
                
