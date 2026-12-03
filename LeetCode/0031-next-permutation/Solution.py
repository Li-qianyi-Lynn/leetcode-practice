class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        1. keypoint:find peak. 1 3 5 6.  4 6 2 1 3 -> 4 6 2 3 1. 13541   1 4 135
            edge case; if not find -> return the reversed nums
        2. swap the keypint with the num in the right side (smallest num larger than keypoint).  
            edge case; if not find -> return the reversed nums
        3. reverse key points' right side 

        """
        n = len(nums)


        # def new_reverse(i,j):
        #     while i < j and i >= 0 and j < n:
        #         nums[i],nums[j] = nums[j],nums[i]
        #         i+=1
        #         j-=1
        
        if n== 1:
            return nums
        #        1. keypoint:find peak. 1 3 5 6.  4 6 2 1 3 -> 4 6 2 3 1. 13541   1 4 135

        peak = nums[-1]
        idx = n-1
        for i in range(n-1,-1,-1):
            if nums[i] < peak:
                peak = nums[i]
                idx = i
                break
            else:
                peak = nums[i]
                idx -= 1
        
        if idx == -1:
            i = 0
            j = n-1
            while i < j and i >= 0 and j < n:
                nums[i],nums[j] = nums[j],nums[i]
                i+=1
                j-=1
            return nums

        smallright = None

        #2
        for i in range(n-1,idx,-1):
            if nums[i] > peak:
                smallright = i
                break

        nums[smallright], nums[idx] = nums[idx],nums[smallright]
    
        #3
        #new_reverse(idx+1,n-1)
        i = idx+1
        j = n-1
        while i < j and i >= 0 and j < n:
            nums[i],nums[j] = nums[j],nums[i]
            i+=1
            j-=1









        




        