class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:

        prefix = [0] * len(nums)
        dct = {}
        mod = [0] * len(nums)
        for i in range(len(nums)):
            prefix[i] = prefix[i-1] + nums[i]
            mod[i] = prefix[i] % k
        
        from collections import Counter
        dct = Counter(mod)
        dct[0] += 1
        return sum(f * (f - 1) // 2 for f in dct.values())
        
        
        