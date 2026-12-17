class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        majority = int(len(nums)/2)
        num_check = {}
        for num in nums:
            num_check[num] = num_check.get(num, 0) + 1

        return next(key for key, val in num_check.items() if val > majority)