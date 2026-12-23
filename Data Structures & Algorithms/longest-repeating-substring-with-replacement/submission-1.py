class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        mx = 0
        l = 0
        dct = {}
        for i in range(len(s)):
            dct[s[i]] = dct.get(s[i],0) + 1
            while l < len(s) and i-l+1 - max(dct.values()) > k:
                dct[s[l]] -=1
                if dct[s[l]] <= 0:
                    del dct[s[l]]
                l+=1
            mx = max(mx,i-l+1)
        return mx


            

