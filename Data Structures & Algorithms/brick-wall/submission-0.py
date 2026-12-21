class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:

        from collections import Counter
        dct = Counter()
        for r in wall:
            prefix = 0
            for i in range(len(r)-1):
                prefix += r[i]
                dct[prefix] += 1
        if not dct:
            return len(wall)
        return len(wall) - max(dct.values())


            






        


