class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        

        lst = []
        
        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            l = i +1
            r = len(nums) -1
            tgt =  -nums[i]
            while l < len(nums) and r < len(nums) and l<r:
                if nums[l] + nums[r] == tgt:
                    lst.append([nums[i], nums[l],nums[r]])
                    l+=1
                    r-=1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1

                    while l < r and nums[r] == nums[r+1]:
                        r -= 1
                    
                elif nums[l] + nums[r] < tgt:
                    l +=1
                else:
                    r -=1
        
        return lst
            
            





            


        

                        

        