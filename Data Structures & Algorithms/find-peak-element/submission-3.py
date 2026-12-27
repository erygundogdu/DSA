class Solution:
    def findPeakElement(self, nums: List[int]) -> int:

        l = 0
        r = len(nums) - 1
        if r == 0:
            return 0
        while l <= r:
            m = (l+r) // 2
            if m-1 < 0:
                if  nums[m] > nums[m+1]:
                    return m
            if m+1 > len(nums)-1:
                if nums[m] > nums[m-1]:
                    return m                
            if  m-1 >= 0 and nums[m-1]< nums[m]  and nums[m] > nums[m+1]:
                return m
            if m-1 >= 0 and nums[m-1] > nums[m]:
                r = m 
            elif nums[m+1] > nums[m] :
                l = m +1
        return -1
            


        
        