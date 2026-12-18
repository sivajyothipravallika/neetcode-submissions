class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        i=0

        for num in nums:
            j = i - 1
            while j>=0 and nums[j]>num:
                nums[j+1] = nums[j]
                j -= 1
            
            nums[j+1] = num
            i += 1
        return nums