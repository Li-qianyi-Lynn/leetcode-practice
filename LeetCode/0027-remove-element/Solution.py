class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        n = len(nums)
        if n == 0:
            return 0
        
        valid = 0
        for num in nums:
            
            if num != val:
                nums[valid] = num
                valid += 1
                
        
        return valid


        