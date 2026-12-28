class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        majority = {}
        n = len(nums)//3
        result = []
        for num in nums:
            majority[num] = majority.get(num,0)+1
        for k,v in majority.items():
            if v > n:
                result.append(k)
        return result
