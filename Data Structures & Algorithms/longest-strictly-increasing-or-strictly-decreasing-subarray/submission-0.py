class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        mx = 0
        start = 0
        for i in range(1,len(nums)):
            if nums[i] > nums[i-1]:
                
                continue
            else:
                mx = max(mx,i-1-start+1)
                start = i
        mx = max(mx,len(nums)-start)
        start_d = 0
        for i in range(1,len(nums)):
            if nums[i] < nums[i-1]:
                continue
            else:
                mx = max(mx,i-1-start_d+1)
                start_d = i
        mx = max(mx,len(nums)-start_d)
        return mx


        