class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:

        cnt = 0
        mul = 1
        l = 0
        if k == 0:
            return 0
        for i,n in enumerate(nums):
            mul = mul * n
            if mul >= k:
                while l <= i and mul >= k:
                    mul = mul / nums[l] 
                    l +=1
            cnt += i-l+1
        return cnt
                



            
        
                
        