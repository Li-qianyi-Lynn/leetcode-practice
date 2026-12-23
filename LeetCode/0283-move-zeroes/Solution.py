class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        valid = 0
        for idx,num in enumerate(nums):
            if num != 0:
                nums[valid] = num
                valid += 1
        
        for i in range(valid,len(nums)):
            nums[i] = 0
        



        