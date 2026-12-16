class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:

        def fact(x):
            if x<=1:
                return 1
            return x*fact(x-1)
        cnt = 0
        mul = 1
        l = 0
        res = []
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
                



            
        
                
        