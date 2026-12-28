class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        

        st = set(nums)
        mx = 0
        cnt = 0
        for n in st:
            if n-1 not in st:
                strt = n
                cnt = 0 
                while strt in st:
                    cnt +=1
                    strt += 1
            mx = max(mx,cnt)
        return mx


        

        
             

        


        